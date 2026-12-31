import re, pathlib, os, subprocess, glob, json, time
from fractions import Fraction

import tkinter as tk 
from datetime import datetime, timedelta
from notify_popup import notify_popup


def get_video_info(input) -> dict:
    input_file = input

    def get_stream_info(input_file, stream_type):

        probe_cmd = [
            "ffprobe",
            "-v", "error",
            "-select_streams", stream_type,
            "-show_entries",
            # "-show_streams",
            # "-show_format",
            # "stream=width,height,avg_frame_rate",
            # "stream=width,height,avg_frame_rate:format_tags=title",  # global title
            "stream=codec_type,codec_name,width,height,avg_frame_rate,"
            "bit_rate,channels,channel_layout,sample_rate:stream_tags=title:"  # stream title
            "format=title,bit_rate,duration,size",
            "-of", "json",
            input_file
        ]

        result = subprocess.run(
            probe_cmd,
            capture_output=True,
            text=True,
            check=True
        )

        # {
        #     "streams": [
        #         {
        #             "codec_type": "video",
        #             "codec_name": "hevc",
        #             "width": 1920,
        #             "height": 1080
        #         },
        #      ]
        # }
    
        # {
        #     "streams" : [
        #         {
        #             "codec_type": "audio",
        #             "codec_name": "aac",
        #             "channels": 6,
        #             "channel_layout": "5.1(side)",
        #             "sample_rate": "48000"
        #         }
        #     ]
        # }


        return json.loads(result.stdout)

    

    video_info = get_stream_info(input_file, "v:0")["format"]
    video_stream_info = get_stream_info(input_file, "v:0")["streams"][0]
    audio_info = get_stream_info(input_file, "a:0")["streams"][0]


    # Title 메타데이터 가져오기
    # global_title = probe_data.get("format", {}).get("tags", {}).get("title", "")
    video_stream_title = video_stream_info.get("tags", {}).get("title","")
    video_info["title"] = video_stream_title

    video_info["width"] = video_stream_info["width"]
    video_info["height"] = video_stream_info["height"]
    video_info["avg_frame_rate"] = video_stream_info["avg_frame_rate"]

    video_info["audio_codec_type"] = audio_info.get("codec_type", "")
    video_info["audio_codec_name"] = audio_info.get("codec_name", "")
    video_info["audio_channels"] = audio_info.get("channels", "")
    video_info["audio_channel_layout"] = audio_info.get("channel_layout", "")
    video_info["audio_sample_rate"] = audio_info.get("sample_rate", "")

    print(f"Input Resolution: {video_info["width"]}x{video_info["height"]}")
    print(f"Input FPS: {video_info["avg_frame_rate"]}")
    print(f"Input Title: {video_info["title"]}")
    print(f"Input audio info: ch-{video_info["audio_channels"]}, ch_layout-{video_info["audio_channel_layout"]}, sample_rate-{video_info["audio_sample_rate"]}")
    print(f"audio_codec_type: {video_info["audio_codec_type"]}, audio_codec_name: {video_info["audio_codec_name"]}")
    return video_info


def make_aom_command(input_dict:dict) -> dict:
    
    bitrate:str = input_dict["bitrate"]
    preset:int = input_dict["preset"]
    audio_rate : str = input_dict["audio_rate"]
    input=""
    prefix=""

    if "other_input" in input_dict and input_dict["other_input"] != "":
        input = input_dict["other_input"]
        prefix = str(pathlib.Path(input).stem)
    elif "episode_input" in input_dict and input_dict["episode_input"] != "":
        input = input_dict["episode_input"]
        prefix = get_episode_from_input(input)
    else:
        raise NotImplementedError
    
    video_info = get_video_info(input)
    source_video_width = int(video_info["width"])
    source_video_height = int(video_info["height"])

    #setting vf_filter
    vf_filter = ""
    vf_scale = ""
    vf_fps = ""
    vf_filter_output = ""

    target_width = input_dict.get("target_width", 0)
    target_height = input_dict.get("target_height", 0)
    target_fps = input_dict.get("target_fps",None)
    
    if source_video_width > 1280 and source_video_height > 760:
        bitrate = input_dict["bigger_bitrate"]

    if source_video_width > target_width or source_video_height > target_height and target_width != 0 and target_height != 0:
        # maintain source resolution when it lower than target
        vf_scale = f"scale={target_width}:{target_height}"

    fps_s = video_info["avg_frame_rate"]  # 30/1, 27000/1001, etc...
    fps_f = float(Fraction(fps_s)) if fps_s != "0/0" else 0
    fps_i = int(Fraction(fps_s)) if fps_s != "0/0" else 0
    # if "target_fps" in input_dict and fps_i != input_dict["target_fps"]:
    if target_fps and fps_i > target_fps:
        vf_fps = f"fps={target_fps}"

    vf_filter = ",".join(filter(None, [vf_fps, vf_scale]))
    if vf_filter:
        vf_filter = f"-vf {vf_filter} "
        vf_filter_output = "" + (f"{target_width}x{target_height}_" if vf_scale else "") + (f"f{target_fps}_" if vf_fps else "")

    # audio layout이 "5.1" 이 아닌 "5.1(side)"인 경우 libopus 에서 에러발생
    audio_channels = video_info.get("audio_channels",0)
    audio_layout = video_info.get("audio_channel_layout", 0)
    audio_command = f"-c:a libopus -b:a {audio_rate}" if audio_layout != "5.1(side)" else "-c:a copy"
    audio_stem = f"_opus{audio_rate}" if audio_layout != "5.1(side)" else "_a_copy"

    stat_file_name = f"{prefix}_aom_stats"
    output_stem = f"{prefix}_libaom-av1_cpu{str(preset)}_b{bitrate}_yuv10b_{vf_filter_output}g300_row-mt-1_tile1x1_lag_i_f35_tune-ssim_2pass_qm1_ch-delta1_tpl1{audio_stem}"
    meta_title = f"title={output_stem}"
    output_name = f"{output_stem}.mkv"

    # cmd_line1 = f"ffmpeg -i {input} -map 0:v:0 -c:v libaom-av1 -usage good -cpu-used {str(max(preset-2,0))} -b:v {bitrate} -pix_fmt yuv420p10le {vf_filter}-g 300 -row-mt 1 -tiles 1x1 -lag-in-frames 35 -tune ssim -pass:v:0 1 -passlogfile:v:0 {stat_file_name} -an -f null /dev/null"
    cmd_line1 = f"ffmpeg -i dummy_input -map 0:v:0 -c:v libaom-av1 -usage good -cpu-used {str(max(preset-2,0))} -b:v {bitrate} -pix_fmt yuv420p10le {vf_filter}-g 300 -row-mt 1 -tiles 1x1 -lag-in-frames 35 -tune ssim -pass:v:0 1 -passlogfile:v:0 dummy_stat_file -an -f null /dev/null"
    # cmd_line2 = f"ffmpeg -i {input} -map 0:v:0 -map '0:a:0?' -c:v libaom-av1 -usage good -cpu-used {str(preset)} -b:v {bitrate} -pix_fmt yuv420p10le {vf_filter}-g 300 -row-mt 1 -tiles 1x1 -lag-in-frames 35 -tune ssim -pass:v:0 2 -passlogfile:v:0 {prefix}_aom_stats -aom-params 'enable-qm=1:enable-chroma-deltaq=1:enable-tpl-model=1'  -c:a libopus -b:a 34k -metadata:s:v:0 title={output_stem} {output_name}"
    cmd_line2 = f"ffmpeg -i dummy_input -map 0:v:0 -map '0:a:0?' -c:v libaom-av1 -usage good -cpu-used {str(preset)} -b:v {bitrate} -pix_fmt yuv420p10le {vf_filter}-g 300 -row-mt 1 -tiles 1x1 -lag-in-frames 35 -tune ssim -pass:v:0 2 -passlogfile:v:0 dummy_stat_file -aom-params 'enable-qm=1:enable-chroma-deltaq=1:enable-tpl-model=1'  {audio_command} -metadata:s:v:0 dummy_title dummy_output"

    # cmd_list1 = ["ffmpeg", "-i", f"{input}", "-map 0:v:0", "-c:v", "libaom-av1", "-usage", "good", "-cpu-used", f"{str(max(preset-2,0))}", "-b:v", f"{bitrate}", "-pix_fmt", "yuv420p10le", ], 

    

    
    cmd_dict = {}
    for i, cmd in enumerate([cmd_line1, cmd_line2]):

        cmd_list = cmd.split(" ")
        # shell 커맨드 안에 작은 따옴표로 감싸져 있는 경우가 있음.
        cmd_list = [re.sub(r"""^(['"])(.*)\1$""", r"\2", x) for x in cmd_list if x.strip()]
        # to restore input having space on it.
        for j, part in enumerate(cmd_list):
            if part == "dummy_input":
                cmd_list[j] = input
            elif part == "dummy_stat_file":
                cmd_list[j] = stat_file_name
            elif part == "dummy_title":
                cmd_list[j] = meta_title
            elif part == "dummy_output":
                cmd_list[j] = output_name

        cmd_dict[f"cmd_list{i+1}"] = cmd_list

        cmd = cmd.replace("dummy_input", f"'{input}'")
        cmd = cmd.replace("dummy_stat_file", f"'{prefix}_aom_stats'")
        cmd = cmd.replace("dummy_title", f"'{meta_title}'")
        cmd = cmd.replace("dummy_output", f"'{output_name}'")
        cmd_dict[f"cmd_line{i+1}"] = cmd

        

    return cmd_dict


def get_episode_from_input(input_name:str) -> str:
    # match = re.findall(r'e_(\d{3,4}).mp4$', input_name)
    # match = re.match(r'e_(\d{3,4}).mp4$', input_name)
    match = re.match(r'e_(\d{3,4})(.mp4|.mkv)$', input_name)
    # match = re.findall(r'e (\d{3,4}).mp4$', 'e 340.mp4')
    if match:
        return f"e_{match.group(1)}"
    else:
        raise ValueError()
    

# def make_aom_command(input_name:str) -> list:
#     prefix = get_episode_from_input(input_name)

#     output_name = f"{prefix}_libaom-av1_cpu2_b150k_yuv10b_g300_row-mt-1_tile1x1_lag_i_f35_tune-ssim_2pass_qm1_ch-delta1_tpl1_opus34k"

#     pass1 = f"ffmpeg -y -i {input_name} -map 0:v:0 -c:v libaom-av1 -usage good -cpu-used 0 -b:v 150k -pix_fmt yuv420p10le -g 300 -row-mt 1 -tiles 1x1 -lag-in-frames 35 -tune ssim -pass:v:0 1 -passlogfile:v:0 {prefix}_aom_stats -an -f null /dev/null"
#     pass2 = f"ffmpeg -i {input_name} -map 0:v:0 -map '0:a:0?' -c:v libaom-av1 -usage good -cpu-used 2 -b:v 150k -pix_fmt yuv420p10le -g 300 -row-mt 1 -tiles 1x1 -lag-in-frames 35 -tune ssim -pass:v:0 2 -passlogfile:v:0 {prefix}_aom_stats -aom-params 'enable-qm=1:enable-chroma-deltaq=1:enable-tpl-model=1'  -c:a libopus -b:a 34k '{output_name}.mkv'"
    
#     return [pass1, pass2]


def make_svtav1_command(input_name:str) -> list:
    prefix = get_episode_from_input(input_name)
    output_name = f"{prefix}_libsvtav1_p0_b150k_yuv10b_g300_rc1_tune0_recl3_la120_hbd1_hl5_qm1_qp1_dlf2_2pass_opus34k.mkv"
    
    pass1 = f"ffmpeg -y -i {input_name} -map 0:v:0 -c:v libsvtav1 -preset 0 -b:v 150k -pix_fmt yuv420p10le -g 300 -svtav1-params 'rc=1:tune=0:lookahead=120:recode-loop=3:hbd-mds=1:hierarchical-levels=5:enable-qm=1:qp-scale-compress-strength=1:enable-dlf=2' -pass:v:0 1 -passlogfile:v:0 svt_stats -an -f null /dev/null"
    pass2 = f"ffmpeg -i {input_name} -map 0:v:0 -map '0:a:0?' -c:v libsvtav1 -preset 0 -b:v 150k -pix_fmt yuv420p10le -g 300 -svtav1-params 'rc=1:tune=0:lookahead=120:recode-loop3:hbd-mds=1:hierarchical-levels=5:enable-qm=1:qp-scale-compress-strength=1:enable-dlf=2' -pass:v:0 2 -passlogfile:v:0 svt_stats -c:a libopus -b:a 34k -benchmark '{output_name}.mkv'"

    return [pass1, pass2]


def make_enc_command(input_name, prefer_dict : dict, default_dict : dict) -> list :
    command = f"-c:v {prefer_dict.get("v_codec", default_dict["v_codec"])} "\
                f"-preset {prefer_dict.get("preset", default_dict["preset"])} "\
                f"-v_bitrate {prefer_dict.get("preset", default_dict["preset"])} "\
    
    raise NotImplementedError

    return [command]



def make_orig_audio_extract_command(input_name) -> list:
    e_nums = re.findall(r'[0-9]{1,4}', input_name)
    return [f"ffmpeg -i '{input_name}' -vn -c:a copy e_{e_nums[0]}_orig_audio.m4a"]


def make_opus_audio_extract_command(input_name) -> list:
    e_nums = re.findall(r'[0-9]{1,4}', input_name)

    return [f"ffmpeg -i '{input_name}' -vn -c:a libopus -b:a 34k e_{e_nums[0]}_opus_audio.opus"]


# def run_encode(workinig_dir:str, e_number:int = 0, use_other_input = None):
def run_encode(input_dict:dict):
    s_time = time.monotonic()
    started_at = datetime.now()
    start_counter = time.perf_counter()

    working_dir = input_dict["working_dir"]
    
    os.chdir(working_dir)
    print("\n\n\n\n")
    print("Python os CWD:", os.getcwd())
    print("\n\n")

    # if use_other_input:
    #     commands = make_aom_command_other_input(use_other_input)
    # else:
    #     commands = make_aom_command(f"e_{e_number}.mp4")

    # commands = make_aom_command(input_dict)
    command_dict = make_aom_command(input_dict)
    command_lines = [command_dict["cmd_line1"], command_dict["cmd_line2"]]
    commands = [command_dict["cmd_list1"], command_dict["cmd_list2"]]

    for i,cmd_list in enumerate(commands):
        # if i==0 : continue  # use when 1-pass already exist.

        print("command start: ",command_lines[i])
        # process = subprocess.Popen(['bash', "-c", "pwd"], stdin=None, stdout=None, stderr=None)
        process = subprocess.Popen(cmd_list, stdin=None, stdout=None, stderr=None)

        process.wait()

        if process.returncode == 0:
            print(f"command {i} done. ({commands[i]})")
            print(command_lines[i])
        else:
            print("FFmpeg 실행 실패:", process.returncode)

    print("ren_encode finished. time: ", time.monotonic()-s_time)

    # making popup
    finished_at = datetime.now()
    elapsed = timedelta(seconds = int(time.perf_counter() - start_counter))
    popup_message = (
        f"{command_dict["cmd_line2"]}\n\n"
        f"started at : {started_at:%Y-%m-%d %H:%M:%S}\n"
        f"finished at : {finished_at:%Y-%m-%d %H:%M:%S}\n"
        f"elapsed : {elapsed}"
    )
    notify_popup(title="enc done.", message=popup_message, log_path=input_dict["log_path"])

    return 


# ffmpeg -i input.mkv \
#     -i english.opus \
#     -i japanese.srt \
#     -i english.srt \
#     -i french.srt \
#     -map 0:v:0 \
#     -map 0:a:0 \
#     -map 1:a:0 \
#     -map 2:s:0 \
#     -map 3:s:0 \
#     -map 4:s:0 \
#     -c copy \
#     -metadata title="Language Learning Video" \
#     -metadata:s:v:0 title="AV1 360p 10bit" \
#     -metadata:s:a:0 title="Japanese (Original)" \
#     -metadata:s:a:0 language=jpn \
#     -metadata:s:a:1 title="English (Dubbed)" \
#     -metadata:s:a:1 language=eng \
#     -metadata:s:s:0 title="Japanese (Original Transcript)" \
#     -metadata:s:s:0 language=jpn \
#     -metadata:s:s:1 title="English (Translation)" \
#     -metadata:s:s:1 language=eng \
#     -metadata:s:s:2 title="French (Translation)" \
#     -metadata:s:s:2 language=fra \
#     -disposition:a:0 default \
#     -disposition:a:1 0 \
#     -disposition:s:0 default \
#     -disposition:s:1 0 \
#     -disposition:s:2 0 \
#     output.mkv

def integrate_mkv_srt(working_dir:str, input_name:str):
    os.chdir(working_dir)
    e_num = get_episode_from_input(input_name)
    
    video_path = glob.glob(f"*{e_num}*.mkv")
    if video_path == []:
        video_path = glob.glob(f"*{e_num}_*.mp4")[0]
    else:
        video_path = video_path[0]

    srt_path = glob.glob(f"*{e_num}*.srt")
    if srt_path:
        srt_path = srt_path[0]
    
    match_mkv = re.match(r'(e_\d{3,4})_(.*)(.mkv|.mp4)$', video_path)
    match_srt = re.match(r'ja_(e_\d{3,4})_(.*).srt$', srt_path)

    if match_mkv and match_srt:
        integ_cmd = f"ffmpeg -i {video_path} -i {srt_path} -map 0:v:0 -map 0:a:0 -map 1:s:0  -c copy -metadata title='{match_mkv.group(1)}_{match_mkv.group(2)}' -metadata:s:s:0 title='{match_srt.group(2)}' -metadata:s:s:0 language=jpn {e_num}_360p.mkv"
        print("integrate command : ", integ_cmd)
        
        cmd_list = integ_cmd.split(" ")
        # shell 커맨드 안에 작은 따옴표로 감싸져 있는 경우가 있음.
        cmd_list = [re.sub(r"""^(['"])(.*)\1$""", r"\2", x) for x in cmd_list if x.strip()]
        process = subprocess.Popen(cmd_list, stdin=None, stdout=None, stderr=None)
        process.wait()

        if process.returncode == 0:
            print(f"command done. ({integ_cmd})")
        else:
            print("FFmpeg 실행 실패:", process.returncode)

    else:
        raise NotImplemented


    return


def run_sequence(base_input_dict:dict, sequence_input:list):
    s_time = time.monotonic()
    inputs = sequence_input
    input_dict = base_input_dict | {}
    input_dict["working_dir"] = None
    input_dict["other_input"] = None
    input_dict["episode_input"] = None

    for i, inp in enumerate(inputs):
        if type(inp) == dict:      
            input_dict = input_dict | inp          # writeover input_dict
            continue
        elif type(inp) == str and inp == "use_base_input_dict":
            input_dict = base_input_dict | {}
            continue

        full_path = pathlib.Path(inp)
        input_dict["working_dir"] = full_path.parent
        input_dict["other_input"] = full_path.name
        run_encode(input_dict)

    print("run_sequence finished. total sequence time: ", time.monotonic()-s_time)
    return


if __name__ == "__main__":
    # default_dict = {
    #                 "v_codec": "libsvtav1", 
    #                 "v_bitrate" : "150k",
    #                 "v_maxrate" : "300k",
                    
    #                 "preset" : "3",

    #                 "a_codec" : "libopus",
    #                 "a_bitrate" : "34k",
    #                 }

    # nvenc_dict = {
    #                 "v_codec": "av1_nvenc",
    #                 "preset" : "p7",
    #                 # "v_bitrate" : "10k",
    #                 "v_bitrate" : "150k",
    #                 # "v_maxrate" : "20k",
    #                 "v_maxrate" : "300k",
    #                 "a_bitrate" : "34k",
                    
    #                 "is_add_additaion_options" : True,
    #                 "additional options" : [
    #                         "-rc vbr",
    #                         "-cq 10",       # 0~60 낮을수록 화질좋음     
    #                         "-multipass fullres",
    #                         "-rc-lookahead 32",
    #                         "-tune hq",
    #                         "-spatial-aq 1",
    #                         "-temporal-aq 1",
    #                         "-vf format=nv12,hwupload_cuda,scale_cuda=640:360",
    #                         # "-vf format=nv12,hwupload_cuda,scale_cuda=960:480",

    #                         ]


    #             }

    # AOM_dict = {
    #                 "v_codec": "libaom-av1",
    # }

    # 640x360, 960x540, 1280x720, 1920x1080
    base_input_dict = {
        "bitrate" : "600k",
        "preset" : 8,
        "audio_rate" : "48k",
        "target_fps" : 30,

        #apply bigger_bitrate when the source over 1280x760.
        "bigger_bitrate" : "800k",

        #maintain source resolution. only resize when the source is higher than target.
        "target_width" : 1920,
        "target_height" : 1080,

        "log_path" : "/home/w-304/cyk_kantAI/encoding_log.txt",
        "working_dir" : "/home/w-304/Downloads/smartden/9주차",

        "episode_input" : "e_344.mp4",
        # other_input has a priority than episode_input
        "other_input" : "01_이론총정리.mp4",
        # "sequence_input" : [
        #     "/home/w-304/Downloads/SeasonⅠ/Lost S01 EP01 720p BluRay x264 NhaNc3.mkv",
        # ]
    }
        

    # sequence_input = [
    # #     # "/home/w-304/Downloads/make_subtitles/e_340.mp4",
    # #     "use_base_input_dict",
    #     "/home/w-304/Downloads/SeasonⅠ/Lost S01 EP21 720p BluRay x264 NhaNc3.mkv",
    #     "/home/w-304/Downloads/SeasonⅠ/Lost S01 EP22 720p BluRay x264 NhaNc3.mkv",
        # "/home/w-304/Downloads/SeasonⅠ/Lost S01 EP23 720p BluRay x264 NhaNc3.mkv",
    # #     {"bitrate":"150k", "preset": 2, "audio_rate" : "34k"},
    # #     "/home/w-304/Downloads/make_subtitles/e_340.mp4"
    #         ]

    sequence_input = [
        "use_base_input_dict",
        "/home/w-304/Downloads/SeasonⅡ/Lost S02E01 720p BluRay nHD x264 NhaNc3.mkv",
        # {"bitrate":"150k", "preset": 2, "audio_rate" : "34k"},
        # "/home/w-304/Downloads/make_subtitles/e_341.mp4"
            ]


    # input_name = "e 337.mp4"
    # run_encode("/home/w-304/Downloads/make_subtitles","344")  # only require number
    # run_encode("/home/w-304/Downloads/smartden/2주차", use_other_input="36_02주차_목_브릿지디자인(lower).mp4")
    
    # run_encode(input_dict)  # encoding using libaom
    run_sequence(base_input_dict, sequence_input)
    # integrate_mkv_srt("/home/w-304/Downloads/make_subtitles","e_340.mkv")

