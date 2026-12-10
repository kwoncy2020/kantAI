#!/bin/bash


#사용법(커맨드에서 인풋받기)
# bash evaluate.sh input.mp4 \
#     nvenc_p7_uhq_150k.mp4 \
#     svtav1_preset2_150k.mp4 \
#     libaom_cpu3_150k.mp4

# (특정 문자열 포함 파일 전부인풋가능)
# bash evaluate.sh input.mp4 *150k*.mp4
# bash evaluate.sh input.mp4 nvenc*.mp4 libaom*.mp4


# if [[ $# -lt 2 ]]; then
#     echo "Usage: $0 reference.mp4 file1.mp4 file2.mp4 ..."
#     exit 1
# fi

# REF="$1"
# shift

# FILES=("$@")




set -e

REF="e 337.mp4"

FILES=(
    # "episode 337_av1_nvenc_p7_vbr_2pass_lahead32_b150_mb300_cq60_opus_34k_turn-hq_s-aq1_t-aq1_vf-nv12.mp4"
    # "episode 337_av1_nvenc_p7_vbr_2pass_lahead32_b150_mb300_cq10_opus_34k_turn-hq_s-aq1_t-aq1_vf-nv12.mp4"
    # "episode 337_av1_nvenc_p7_vbr_2pass_lahead32_b150_mb300_opus_34k_turn-hq_s-aq1_t-aq1_vf-nv12.mp4"
    # "episode 337_libaom-av1_cpu3_b150k_yuv10b_g300_row-mt-1_tile1x1_lag_i_f35_tune-ssim_2pass_qm1_ch-delta1_tpl1.mp4"
    # "episode 337_libaom-av1_cpu2_b150k_yuv10b_g300_row-mt-1_tile1x1_lag_i_f35_tune-ssim_2pass_qm1_ch-delta1_tpl1.mp4"
    # "episode 337_libsvtav1_p2_b150k_yuv10b_g300_rc1_tune0_2pass_opus34k.mp4"
    # "episode 337_libsvtav1_p2_b150k_yuv10b_g300_rc1_tune0_recl3_la120_hbd1_hl5_qm8-15_qp1_2pass_opus34k.mp4"
    # "episode 337_libsvtav1_p2_b150k_yuv10b_g300_rc1_tune0_recl3_la120_hbd1_hl5_qm1_qp1_dlf2_2pass_opus34k.mp4"
    # "episode 337_libsvtav1_p1_b150k_yuv10b_g300_rc1_tune0_recl3_la120_hbd1_hl5_qm1_qp1_dlf2_2pass_opus34k.mp4"
    # "episode 337_libsvtav1_p0_b150k_yuv10b_g300_rc1_tune0_recl3_la120_hbd1_hl5_qm1_qp1_dlf2_2pass_opus34k.mp4"
)


THREADS=$(nproc)

mkdir -p metrics

for FILE in "${FILES[@]}"; do

    # 파일 존재 여부 확인
    if [[ ! -f "$FILE" ]]; then
        echo "[WARNING] File not found: $FILE"
        continue
    fi

    # 경로 및 확장자 제거
    NAME=$(basename "$FILE")
    NAME="${NAME%.*}"

    echo "========================================"
    echo "Evaluating: $FILE"
    echo "========================================"

    # 실제 비트레이트 및 영상 정보
    ffprobe -v error \
        -select_streams v:0 \
        -show_entries stream=codec_name,width,height,bit_rate,avg_frame_rate,pix_fmt \
        -of json "$FILE" \
        > "metrics/${NAME}_info.json"

    # 360p 원본 해상도 평가
    ffmpeg -hide_banner -i "$FILE" -i "$REF" \
        -lavfi \
        "[0:v]settb=AVTB,setpts=PTS-STARTPTS,format=yuv420p10le[d]; \
         [1:v]settb=AVTB,setpts=PTS-STARTPTS,format=yuv420p10le[r]; \
         [d][r]libvmaf=model=version=vmaf_v0.6.1:feature='name=psnr|name=float_ssim|name=float_ms_ssim':log_fmt=json:log_path='metrics/${NAME}_360p.json':n_threads=${THREADS}" \
        -an -f null -

    # 1080p 확대 평가
    ffmpeg -hide_banner -i "$FILE" -i "$REF" \
        -lavfi \
        "[0:v]scale=1920:1080:flags=bicubic,format=yuv420p10le,settb=AVTB,setpts=PTS-STARTPTS[d]; \
         [1:v]scale=1920:1080:flags=bicubic,format=yuv420p10le,settb=AVTB,setpts=PTS-STARTPTS[r]; \
         [d][r]libvmaf=model='version=vmaf_v0.6.1\:name=vmaf|version=vmaf_v0.6.1neg\:name=vmaf_neg':log_fmt=json:log_path='metrics/${NAME}_1080p.json':n_threads=${THREADS}" \
        -an -f null -


    # XPSNR 평가
    ffmpeg -hide_banner -i "$FILE" -i "$REF" \
        -lavfi \
        "[0:v]settb=AVTB,setpts=PTS-STARTPTS,format=yuv420p10le[d]; \
         [1:v]settb=AVTB,setpts=PTS-STARTPTS,format=yuv420p10le[r]; \
         [d][r]xpsnr=stats_file='metrics/${NAME}_xpsnr.log'" \
        -an -f null -

    echo "[DONE] $FILE"

done

echo "All evaluations completed."