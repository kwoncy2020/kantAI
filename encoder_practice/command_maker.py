import re
"""  원본해상도에서 평가 vmaf, psnr, ms-ssim
ffmpeg -i output_aom.mp4 -i input.mp4 \
    -filter_complex \
    "[0:v]settb=AVTB,setpts=PTS-STARTPTS,format=yuv420p10le[dist]; \
     [1:v]settb=AVTB,setpts=PTS-STARTPTS,format=yuv420p10le[ref]; \
     [dist][ref]libvmaf=model=version=vmaf_v0.6.1:feature='name=psnr|name=float_ssim|name=float_ms_ssim':log_fmt=json:log_path=metrics_360p.json:n_threads=8" \
    -an -f null -

"""

""" 원본해상도에서 평가 xpsnr

ffmpeg -i output_aom.mp4 -i input.mp4 \
    -filter_complex \
    "[0:v]settb=AVTB,setpts=PTS-STARTPTS,format=yuv420p10le[dist]; \
     [1:v]settb=AVTB,setpts=PTS-STARTPTS,format=yuv420p10le[ref]; \
     [dist][ref]xpsnr=stats_file=xpsnr_360p.log" \
    -an -f null -

"""

""" 360p -> 1080p 리스케일링 후 평가 

ffmpeg -i output_aom.mp4 -i input.mp4 \
    -filter_complex \
    "[0:v]scale=1920:1080:flags=bicubic,format=yuv420p10le,settb=AVTB,setpts=PTS-STARTPTS[dist]; \
     [1:v]scale=1920:1080:flags=bicubic,format=yuv420p10le,settb=AVTB,setpts=PTS-STARTPTS[ref]; \
     [dist][ref]libvmaf=model='version=vmaf_v0.6.1:name=vmaf|version=vmaf_v0.6.1neg:name=vmaf_neg':log_fmt=json:log_path=metrics_1080p.json:n_threads=8" \
    -an -f null -

"""


def make_enc_command(input_name, prefer_dict : dict, default_dict : dict) -> str :
    command = f"-c:v {prefer_dict.get("v_codec", default_dict["v_codec"])} "\
                f"-preset {prefer_dict.get("preset", default_dict["preset"])} "\
                f"-v_bitrate {prefer_dict.get("preset", default_dict["preset"])} "\


    return command

def make_orig_audio_extract_command(input_name):
    e_nums = re.findall(r'[0-9]{1,4}', input_name)
    return f"ffmpeg -i '{input_name}' -vn -c:a copy episode_{e_nums[0]}_orig_audio.m4a"


def make_opus_audio_extract_command(input_name):
    e_nums = re.findall(r'[0-9]{1,4}', input_name)

    return f"ffmpeg -i '{input_name}' -vn -c:a copy episode_{e_nums[0]}_opus_audio.opus"
    

if __name__ == "__main__":
    default_dict = {
                    "v_codec": "libsvtav1", 
                    "v_bitrate" : "150k",
                    "v_maxrate" : "300k",
                    
                    "preset" : "3",

                    "crf" : 28,

                    "a_codec" : "libopus",
                    "a_bitrate" : "48k",
                    }


    nvenc_dict = {
                    "v_codec": "av1_nvenc",
                    "preset" : "p7",
                    # "v_bitrate" : "10k",
                    "v_bitrate" : "150k",
                    # "v_maxrate" : "20k",
                    "v_maxrate" : "300k",
                    "a_bitrate" : "34k",
                    
                    "b_add_additaion_options" : True,
                    "additional options" : [
                            "-rc vbr",
                            "-cq 10",       # 0~60 낮을수록 화질좋음     
                            "-multipass fullres",
                            "-rc-lookahead 32",
                            "-tune hq",
                            "-spatial-aq 1",
                            "-temporal-aq 1",
                            "-vf format=nv12,hwupload_cuda,scale_cuda=640:360",
                            # "-vf format=nv12,hwupload_cuda,scale_cuda=960:480",

                            ]


                }

    input_name = "episode 337_av1_nvenc_p7_vbr_2pass_lahead32_b150_mb300_cq60_opus_34k_turn-hq_s-aq1_t-aq1_vf-nv12.mp4"

    print("make_enc_command")
    print(make_enc_command(input_name, nvenc_dict,default_dict))
    print("make_orig_audio_extract_command")
    print(make_orig_audio_extract_command(input_name))
    print("make_opus_audio_extract_command")
    print(make_opus_audio_extract_command(input_name))

