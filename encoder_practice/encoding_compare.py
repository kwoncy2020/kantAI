import pathlib, time, os, subprocess

from command_maker import get_video_info

def make_mix_video_command(args:dict):
    v1_path = pathlib.Path(args["parent_v1"])
    v2_path = pathlib.Path(args["target_v2"])

    working_dir = str(v1_path.parent)
    os.chdir(working_dir)
    encoded_video_info = get_video_info(v2_path)
    output_name = f"{v1_path.stem}_compared.mkv"



    filter_complex = ( # 각 영상별 중앙부분을 절반크기씩
        "[0:v]scale=-2:720,"
        "crop=iw/2:ih:iw/4:0[left];"
        "[1:v]scale=-2:720,"
        "crop=iw/2:ih:iw/4:0[right];"
        "[left][right]hstack=inputs=2[out]"
    )

    use_ffv1_codec = ["-c:v", "ffv1"]   #무손실 용량 너무 큼
    use_x264_codec = ["-c:v", "libx264", "-preset", "medium", "-qp", "0", "-pix_fmt", "yuv420p10le",] #무손실 인코딩시간측정필요
    use_x265_codec = ["-c:v", "libx265", "-preset", "medium", "-crf", "12", "-pix_fmt", "yuv420p10le",] # 손실이지만 사람눈으로 비교할땐 사용가능한듯.

    partial = ["-ss", "00:00:00"]
    partial = ["-ss", "00:20:00"]
    partial_duration = ["-t","30"]
    use_partial = True
    use_partial = False

    if not use_partial:
        partial = []
        partial_duration = []

    cmd_list = [
        "ffmpeg", "-y", 
        *partial, 
        "-i", str(v1_path),
        *partial, 
        "-i", str(v2_path),
        "-filter_complex", filter_complex,               
        "-map", "[out]", "-an", 
        *use_x264_codec,
        "-metadata:s:v:0", f"title={encoded_video_info["title"]}",
        # "","","", 
        *partial_duration,
        output_name]

    cmd_list = list(filter(None,cmd_list))
    subprocess.run(cmd_list, capture_output=True, text= True, check=True)
    print(cmd_list)
    
    return




if __name__ == "__main__":
    input_dict = {
        "parent_v1" : "/home/w-304/Downloads/SeasonⅠ/Lost S01 EP01 720p BluRay x264 NhaNc3.mkv" ,
        "target_v2" : "/home/w-304/Downloads/SeasonⅠ/Lost S01 EP01 720p BluRay x264 NhaNc3_libaom-av1_cpu5_b600k_yuv10b_g300_row-mt-1_tile1x1_lag_i_f35_tune-ssim_2pass_qm1_ch-delta1_tpl1_opus48k.mkv"
    }

    make_mix_video_command(input_dict)