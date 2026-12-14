import re, pathlib, os, subprocess, glob

def make_aom_command_other_input(other_input_name:str) ->list:
    input = other_input_name
    bitrate = "300k"
    preset = 4 

    output_name = f"{input}_libaom-av1_cpu{str(preset)}_b{bitrate}_yuv10b_g300_row-mt-1_tile1x1_lag_i_f35_tune-ssim_2pass_qm1_ch-delta1_tpl1_opus34k"
    
    cmd1 = f"ffmpeg -i {input} -map 0:v:0 -c:v libaom-av1 -usage good -cpu-used {str(max(preset-2,0))} -b:v {bitrate} -pix_fmt yuv420p10le -g 300 -row-mt 1 -tiles 1x1 -lag-in-frames 35 -tune ssim -pass:v:0 1 -passlogfile:v:0 {input}_aom_stats -an -f null /dev/null"
    cmd2 = f"ffmpeg -i {input} -map 0:v:0 -map '0:a:0?' -c:v libaom-av1 -usage good -cpu-used {str(preset)} -b:v {bitrate} -pix_fmt yuv420p10le -g 300 -row-mt 1 -tiles 1x1 -lag-in-frames 35 -tune ssim -pass:v:0 2 -passlogfile:v:0 {input}_aom_stats -aom-params 'enable-qm=1:enable-chroma-deltaq=1:enable-tpl-model=1'  -c:a libopus -b:a 34k {output_name}.mkv"
    
    return [cmd1,cmd2]


def get_episode_from_input(input_name:str) -> str:
    # match = re.findall(r'e_(\d{3,4}).mp4$', input_name)
    # match = re.match(r'e_(\d{3,4}).mp4$', input_name)
    match = re.match(r'e_(\d{3,4})(.mp4|.mkv)$', input_name)
    # match = re.findall(r'e (\d{3,4}).mp4$', 'e 340.mp4')
    if match:
        return f"e_{match.group(1)}"
    else:
        raise ValueError()
    

def make_aom_command(input_name:str) -> list:
    prefix = get_episode_from_input(input_name)

    output_name = f"{prefix}_libaom-av1_cpu2_b150k_yuv10b_g300_row-mt-1_tile1x1_lag_i_f35_tune-ssim_2pass_qm1_ch-delta1_tpl1_opus34k"

    pass1 = f"ffmpeg -y -i {input_name} -map 0:v:0 -c:v libaom-av1 -usage good -cpu-used 0 -b:v 150k -pix_fmt yuv420p10le -g 300 -row-mt 1 -tiles 1x1 -lag-in-frames 35 -tune ssim -pass:v:0 1 -passlogfile:v:0 {prefix}_aom_stats -an -f null /dev/null"
    pass2 = f"ffmpeg -i {input_name} -map 0:v:0 -map '0:a:0?' -c:v libaom-av1 -usage good -cpu-used 2 -b:v 150k -pix_fmt yuv420p10le -g 300 -row-mt 1 -tiles 1x1 -lag-in-frames 35 -tune ssim -pass:v:0 2 -passlogfile:v:0 {prefix}_aom_stats -aom-params 'enable-qm=1:enable-chroma-deltaq=1:enable-tpl-model=1'  -c:a libopus -b:a 34k '{output_name}.mkv'"
    
    return [pass1, pass2]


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


def run_encode(workinig_dir:str, e_number:int = 0, use_other_input = None):
    os.chdir(workinig_dir)
    print("Python os CWD:", os.getcwd())

    if use_other_input:
        commands = make_aom_command_other_input(use_other_input)
    else:
        commands = make_aom_command(f"e_{e_number}.mp4")


    for i,com in enumerate(commands):
        print(f"command : {com}")
        # result = subprocess.run(com.split(" "), shell=True, capture_output=True, text=True)
        cmd_list = com.split(" ")
        # shell 커맨드 안에 작은 따옴표로 감싸져 있는 경우가 있음.
        cmd_list = [re.sub(r"""^(['"])(.*)\1$""", r"\2", x) for x in cmd_list if x.strip()]

        # process = subprocess.Popen(['bash', "-c", "pwd"], stdin=None, stdout=None, stderr=None)
        process = subprocess.Popen(cmd_list, stdin=None, stdout=None, stderr=None)

        process.wait()

        if process.returncode == 0:
            print(f"command {i} done. ({commands[i]})")
        else:
            print("FFmpeg 실행 실패:", process.returncode)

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

if __name__ == "__main__":
    default_dict = {
                    "v_codec": "libsvtav1", 
                    "v_bitrate" : "150k",
                    "v_maxrate" : "300k",
                    
                    "preset" : "3",

                    "a_codec" : "libopus",
                    "a_bitrate" : "34k",
                    }

    nvenc_dict = {
                    "v_codec": "av1_nvenc",
                    "preset" : "p7",
                    # "v_bitrate" : "10k",
                    "v_bitrate" : "150k",
                    # "v_maxrate" : "20k",
                    "v_maxrate" : "300k",
                    "a_bitrate" : "34k",
                    
                    "is_add_additaion_options" : True,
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

    AOM_dict = {
                    "v_codec": "libaom-av1",
    }


    # input_name = "e 337.mp4"
    run_encode("/home/w-304/Downloads/smartden/1주차",use_other_input="03_기초용어이론02.mp4")
    # run_encode("/home/w-304/Downloads/make_subtitles","344")  # only require number
    # integrate_mkv_srt("/home/w-304/Downloads/make_subtitles","e_340.mkv")



    # print("make_enc_command")
    # print(make_enc_command(input_name, nvenc_dict,default_dict))
    # print("make_orig_audio_extract_command")
    # print(make_orig_audio_extract_command(input_name))
    # print("make_opus_audio_extract_command")
    # print(make_opus_audio_extract_command(input_name))

