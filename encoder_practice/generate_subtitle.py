import torch
from transformers import (
    AutoProcessor,
    AutoModelForSpeechSeq2Seq,
)
import srt
from datetime import timedelta
from html import escape

import json, subprocess, re
from pathlib import Path
import numpy as np


def evaluate_timestamps(words, audio_duration=None):

    durations = []
    gaps = []
    boundaries = []

    invalid_count = 0
    overlap_count = 0
    reverse_count = 0
    out_of_range_count = 0

    previous_start = None
    previous_end = None

    for i, word in enumerate(words):

        text = word["text"]
        start, end = word["timestamp"]

        # 유효하지 않은 타임스탬프 검사
        if (
            start is None
            or end is None
            or not np.isfinite(start)
            or not np.isfinite(end)
            or start < 0
            or end <= start
        ):
            invalid_count += 1
            print(f"Invalid timestamp [{i}]: {word}")
            continue

        durations.append(end - start)
        boundaries.extend([start, end])

        # 오디오 범위 초과 검사
        if audio_duration is not None:
            if end > audio_duration + 0.05:
                out_of_range_count += 1

        if previous_end is not None:

            gap = start - previous_end

            if gap < -0.001:
                overlap_count += 1
            else:
                gaps.append(max(0, gap))

        # 시간 역순 검사
        if previous_start is not None:
            if start < previous_start - 0.001:
                reverse_count += 1

        previous_start = start
        previous_end = end

    durations = np.asarray(durations)
    gaps = np.asarray(gaps)
    boundaries = np.asarray(boundaries)

    if not len(durations):
        print("No valid timestamps.")
        return

    # 80ms 배수인 타임스탬프 비율
    grid_80ms = np.mean(
        np.isclose(
            boundaries / 0.08,
            np.round(boundaries / 0.08),
            atol=0.001,
            rtol=0,
        )
    ) * 100

    print("\n========== TIMESTAMP REPORT ==========")

    print(f"Total tokens        : {len(words)}")
    print(f"Valid tokens        : {len(durations)}")
    print(f"Invalid timestamps  : {invalid_count}")
    print(f"Overlaps            : {overlap_count}")
    print(f"Reverse timestamps  : {reverse_count}")
    print(f"Out of range        : {out_of_range_count}")

    print(
        f"First timestamp     : "
        f"{boundaries.min():.3f}s"
    )
    print(
        f"Last timestamp      : "
        f"{boundaries.max():.3f}s"
    )

    if audio_duration is not None:
        print(
            f"Audio duration      : "
            f"{audio_duration:.3f}s"
        )
        print(
            f"Trailing gap        : "
            f"{audio_duration - boundaries.max():.3f}s"
        )

    print("\n----------- Token duration -----------")

    print(f"Mean                : {durations.mean():.3f}s")
    print(f"Median              : {np.median(durations):.3f}s")
    print(f"Minimum             : {durations.min():.3f}s")
    print(f"Maximum             : {durations.max():.3f}s")
    print(f"P5                  : {np.percentile(durations, 5):.3f}s")
    print(f"P95                 : {np.percentile(durations, 95):.3f}s")

    print(f"Below 50ms          : {np.sum(durations < 0.05)}")
    print(f"Above 3s            : {np.sum(durations > 3.0)}")

    print("\n------------ Silence gaps ------------")

    print(f"Gaps above 3s       : {np.sum(gaps > 3.0)}")
    print(f"Gaps above 10s      : {np.sum(gaps > 10.0)}")

    if len(gaps):
        print(f"Maximum gap         : {gaps.max():.3f}s")

    print("\n------------ Time resolution ---------")

    print(f"80ms grid ratio     : {grid_80ms:.2f}%")

    print("======================================")


def words_to_srt(
    words,
    highlight_words=True,
    max_duration=6.0,
    max_gap=0.6,
    args:dict={},
):
    language = args.get("language","ja")
    max_chars = 30 if language == "ja" else 60
    
    subtitles = []
    segments = []
    buffer = []

    # 일본어는 단어 사이에 공백을 추가하지 않음
    separator = "" if language == "ja" else " "

    if max_chars is None:
        max_chars = 32 if language == "ja" else 75

    sentence_endings = (".", "?", "!", "。", "？", "！")

    # -----------------------------------------
    # 1. 단어들을 문장 또는 자막 구간으로 그룹화
    # -----------------------------------------
    for word in words:
        text = word["text"].strip()
        ts = word["timestamp"]

        if not text or ts is None:
            continue

        ws, we = ts

        if ws is None or we is None or we <= ws:
            continue

        # SRT의 시간 단위인 밀리초로 변환
        ws = max(0, round(ws * 1000))
        we = round(we * 1000)

        if we <= ws:
            continue

        if buffer:
            segment_start = buffer[0]["start"]
            segment_end = max(w["end"] for w in buffer)

            next_text = separator.join(
                [w["text"] for w in buffer] + [text]
            )

            should_split = (
                ws - segment_end > max_gap * 1000
                or we - segment_start > max_duration * 1000
                or len(next_text) > max_chars
            )

            if should_split:
                segments.append(buffer)
                buffer = []

        buffer.append({
            "text": text,
            "start": ws,
            "end": we,
        })

        if text.endswith(sentence_endings):
            segments.append(buffer)
            buffer = []

    if buffer:
        segments.append(buffer)

    # -----------------------------------------
    # 2. SRT 자막 추가 함수
    # -----------------------------------------
    def add_subtitle(start, end, content):
        if end <= start:
            return

        subtitles.append(
            srt.Subtitle(
                index=len(subtitles) + 1,
                start=timedelta(milliseconds=start),
                end=timedelta(milliseconds=end),
                content=content,
            )
        )

    # -----------------------------------------
    # 3. 특정 단어에 밑줄을 적용하는 함수
    # -----------------------------------------
    def render_text(segment, highlight_index=None):
        tokens = []

        for i, word in enumerate(segment):
            text = escape(word["text"], quote=False)

            if i == highlight_index:
                text = f"<u>{text}</u>"

            tokens.append(text)

        return separator.join(tokens)

    # -----------------------------------------
    # 4. 각 구간을 SRT 자막으로 변환
    # -----------------------------------------
    for segment_idx, segment in enumerate(segments):

        segment_start = segment[0]["start"]
        segment_end = max(w["end"] for w in segment)

        # 다음 자막과 시간 중첩 방지
        if segment_idx + 1 < len(segments):
            next_start = segments[segment_idx + 1][0]["start"]
            segment_end = min(segment_end, next_start)

        if segment_end <= segment_start:
            continue

        plain_text = render_text(segment)

        # 일반 SRT 모드
        if not highlight_words:
            add_subtitle(
                segment_start,
                segment_end,
                plain_text,
            )
            continue

        # Highlight SRT 모드
        cursor = segment_start

        for i, word in enumerate(segment):

            ws = max(word["start"], cursor)
            ws = min(ws, segment_end)

            we = min(word["end"], segment_end)

            # 다음 단어와 시간 중첩 방지
            if i + 1 < len(segment):
                we = min(
                    we,
                    segment[i + 1]["start"],
                )

            # 단어 사이의 무음 구간: 밑줄 없이 표시
            if ws > cursor:
                add_subtitle(
                    cursor,
                    ws,
                    plain_text,
                )
                cursor = ws

            # 현재 발음 중인 단어에 밑줄 표시
            if we > ws:
                highlighted_text = render_text(
                    segment,
                    highlight_index=i,
                )

                add_subtitle(
                    ws,
                    we,
                    highlighted_text,
                )

                cursor = we

        # 마지막에 남은 구간 처리
        if cursor < segment_end:
            add_subtitle(
                cursor,
                segment_end,
                plain_text,
            )

    subtitle_text = srt.compose(subtitles)

    with open(Path(args["video_path_parent"]) / f"{args["language"]}_{args["video_path_short_stem"]}_cohere2_2B_highlight.srt", "w", encoding="utf-8") as f:
        f.write(subtitle_text)
    
    return 


def get_cohere2_words(args:dict={}):

    MODEL_ID = "CohereLabs/cohere-transcribe-2.0"
    AUDIO_PATH = args["audio_path"]
    LANGUAGE = args.get("language","ja")

    processor = AutoProcessor.from_pretrained(MODEL_ID)

    model = AutoModelForSpeechSeq2Seq.from_pretrained(
        MODEL_ID,
        device_map="auto",
    ).eval()

    inputs = processor.apply_transcription_request(
        AUDIO_PATH,
        language=LANGUAGE,
        transcript_mode="verbatim",
    )

    # 전체데이터 전부 gpu에 전달 방지로 주석처리(OOM 발생함)
    # inputs = inputs.to(
    #     model.device,
    #     dtype=model.dtype,
    # )


    #####################################3
    print("Model dtype:", model.dtype)
    print("Model device:", model.device)

    print(
        "Allocated:",
        torch.cuda.memory_allocated() / 1024**3,
        "GiB",
    )
    for key, value in inputs.items():
        if isinstance(value, torch.Tensor):
            print(
                key,
                "shape:", value.shape,
                "dtype:", value.dtype,
                "device:", value.device,
            )
        else:
            print(key, type(value))

    print("Batch size:", inputs["input_features"].shape[0])

    print(
        "Audio chunk count:",
        len(inputs["audio_chunk_index"]),
    )

    print(
        "Attention implementation:",
        model.config._attn_implementation,
    )
    #################################
    @torch.inference_mode()
    def transcribe_audio(
        audio,
        processor,
        model,
        language="en",
        batch_size=1,
    ):
        # 전체 음성을 전처리하되 CPU에 유지
        inputs = processor.apply_transcription_request(
            audio,
            language=language,
            transcript_mode="verbatim",
        )

        num_chunks = inputs["input_features"].shape[0]

        print(f"Total chunks: {num_chunks}")
        print(f"Batch size: {batch_size}")

        # 각 Chunk의 실제 지속 시간 계산
        feature_extractor = processor.feature_extractor

        hop_duration = (
            feature_extractor.hop_length
            / feature_extractor.sampling_rate
        )

        chunk_durations = (
            inputs["attention_mask"].sum(dim=-1)
            * hop_duration
        ).tolist()

        all_words = []
        offset = 0.0

        for start in range(0, num_chunks, batch_size):

            end = min(start + batch_size, num_chunks)

            torch.cuda.reset_peak_memory_stats()

            # 현재 Batch의 Tensor만 GPU에 전달
            batch = {
                "input_features": inputs["input_features"][
                    start:end
                ].to(
                    device=model.device,
                    dtype=model.dtype,
                ),

                "attention_mask": inputs["attention_mask"][
                    start:end
                ].to(model.device),

                "decoder_input_ids": inputs["decoder_input_ids"][
                    start:end
                ].to(model.device),
            }

            # 음성인식 + 10ms Alignment
            outputs = model.generate(
                **batch,
                return_alignment_logits=True,
                num_beams=1,
                do_sample=False,
            )

            #####################debugging alignment ###########
            alignment_logits = outputs.alignment_logits

            print(
                "CTC logits shape:",
                alignment_logits.word_timestamp_logits.shape,
            )

            boundary_logits = alignment_logits.word_boundary_logits

            print(
                "Boundary logits shape:",
                boundary_logits.shape
                if boundary_logits is not None
                else None,
            )
            ###################################################

            transcripts = processor.decode(
                outputs.sequences,
                skip_special_tokens=True,
            )

            # 각 Chunk를 독립적인 오디오처럼 정렬
            timestamps = processor.align_word_timestamps(
                transcripts,
                outputs.alignment_logits,
                batch["attention_mask"],
                language=language,
            )

            ### for debugging 80ms boundary
            for i, result in enumerate(timestamps):

                print(f"Chunk: {start + i + 1}")
                print("Transcript:", result["text"])
                print("Alignment error:", result.get("alignment_error"))
                print("Unaligned words:", result.get("unaligned_words"))
            ###########################

            for i, result in enumerate(timestamps):

                for word in result["chunks"]:

                    ws, we = word["timestamp"]

                    if ws is None or we is None:
                        continue

                    all_words.append({
                        "text": word["text"],
                        "timestamp": (
                            round(float(ws) + offset, 3),
                            round(float(we) + offset, 3),
                        ),
                    })

                if result.get("alignment_error"):
                    print(
                        "Alignment warning:",
                        result["alignment_error"],
                    )

                # 다음 Chunk의 원본 오디오 기준 시작 시간
                offset += chunk_durations[start + i]

            peak_memory = (
                torch.cuda.max_memory_allocated()
                / 1024**3
            )

            # GPU Tensor 참조 제거
            del batch
            del outputs
            del transcripts
            del timestamps

            allocated = (
                torch.cuda.memory_allocated()
                / 1024**3
            )

            print(
                f"[{end}/{num_chunks}] "
                f"Progress: {end / num_chunks * 100:.1f}% | "
                f"VRAM: {allocated:.2f} GiB | "
                f"Peak: {peak_memory:.2f} GiB"
            )
            
            
            
        
        return all_words

    
    audio_path = Path(AUDIO_PATH)
    words = transcribe_audio(AUDIO_PATH, processor, model, LANGUAGE, 1)
    # 모델 결과 json 저장
    timestamps_json_path = f"{audio_path.parent / audio_path.stem}_words_timestamps.json"
    args["timestamps_json_path"] = timestamps_json_path
    with open(timestamps_json_path, "w", encoding="utf-8") as f:
        json.dump(
            words,
            f,
            ensure_ascii=False,
            indent=2,
        )
    
    # for word in words:
        # print(word)
    
    
    return words

    
def add_audio_path_from_video_to_args(args:dict) -> dict:
    # video_full_name = "ABCDEF 1234_example_bitrate150k.txt"
    
    audio_path = Path(args["video_path_parent"]) / f"{args["video_path_short_stem"]}.flac"
    args["audio_path"] = str(audio_path)

    subprocess.run([
    "ffmpeg", "-y",
    "-i", args["video_path"],
    "-map", "0:a:0",
    "-c:a", "flac",
    "-compression_level", "0",
    audio_path
], check=True)
    
    return args


def init_args(args:dict):
    video_path = Path(args["video_path"])
    video_full_name = video_path.stem
    args["video_path_full_stem"] = str(video_path.stem)
    args["video_path_parent"] = str(video_path.parent)
    match = re.search(r'([A-Za-z]+_\d{3,4})', video_full_name)

    if match:
        video_short_stem = match.group(1)
    else:
        raise ValueError(f"잘못된 파일명 형식입니다: {video_full_name}")

    args["video_path_short_stem"] = str(video_short_stem)


    return


if __name__ == '__main__':

    # args에 입력한 video_path 에서 음성을 추출하고 해당 video가 위치한 곳에 음성인식결과 저장함.
    args = {
        "language" : "ja",  # "en", "ja", "fr", "ko", None
        # "video_path" : "e 337.mp4",
        "video_path" : "/home/w-304/Downloads/make_subtitles/e_343.mp4",

        # below will be filled with init_args() and add_audio_path_from_video_to_args()
        "video_path_parent" : "",
        "video_path_full_stem" : "",
        "video_path_short_stem" : "",
        "audio_path" : "",

        "timestamps_json_path" : "",

    }
    init_args(args)  # add important keys to erase duplicate rebundant values.

    add_audio_path_from_video_to_args(args)
    print(args)

    words = get_cohere2_words(args)
    words_to_srt(words,args=args)


    audio_path = args["audio_path"]
    json_path = Path(args["timestamps_json_path"])
    # json_path = Path("/home/w-304/Downloads/make_subtitles/e_340_words_timestamps.json")
    with json_path.open("r", encoding="utf-8") as f:
        words = json.load(f)

    evaluate_timestamps(words)







# import torch
# from qwen_asr import Qwen3ForcedAligner

# aligner = Qwen3ForcedAligner.from_pretrained(
#     "Qwen/Qwen3-ForcedAligner-0.6B",
#     dtype=torch.bfloat16,
#     device_map="cuda:0",
# )

# results = aligner.align(
#     audio="audio_chunk.wav",
#     text=transcript,
#     language="English",
# )

# for item in results[0]:
#     print(
#         item.text,
#         item.start_time,
#         item.end_time,
#     )