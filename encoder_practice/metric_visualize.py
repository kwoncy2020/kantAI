#use evaluate.sh first

# ============================================================
# Evaluation Metrics
# ============================================================
#
# kbps (Video Bitrate)
#   - 초당 영상 데이터 크기 (kilobits/sec)    - 중요도 매우 높음
#   - 동일 화질에서 낮을수록 압축 효율이 높음
#   - 동일 비트레이트에서는 아래 화질 지표가 높을수록 좋음
#
# VMAF (Video Multi-Method Assessment Fusion)  - 중요도 매우 높음
#   - 여러 영상 특징을 결합하여 인간의 인지 화질을 예측
#   - 일반적인 범위: 0~100, 높을수록 좋음
#   - 90 이상 : 매우 높은 인지 화질
#   - 80~90   : 높은 인지 화질
#   - 70~80   : 비교적 양호한 인지 화질
#   - 60~70   : 화질 저하가 인지될 수 있음
#   - 60 미만 : 비교적 큰 화질 저하
#   - 현재 평가에서는 1080p 업스케일 후 측정
#
# NEG (VMAF No Enhancement Gain)         - 중요도 매우 높음
#   - 영상 향상 처리에 따른 VMAF 점수 상승 효과를 억제
#   - 일반적인 범위: 0~100, 높을수록 좋음
#   - 인코더 자체의 압축 효율 비교에 유용
#   - 현재 평가에서는 1080p 업스케일 후 측정
#
# P5 (5th Percentile VMAF)                 - 중요도 높음
#   - 전체 프레임의 VMAF 점수 중 하위 5%에 해당하는 경계값
#   - 일반적인 범위: 0~100, 높을수록 좋음
#   - 복잡한 장면이나 움직임이 많은 장면의 화질 평가에 유용
#   - 평균 VMAF가 높더라도 P5가 낮으면 일부 구간의 화질이
#     크게 저하되었을 가능성이 있음
#   - 하위 5% 프레임의 평균값과는 다른 지표임
#
# MS-SSIM (Multi-Scale SSIM)      - 중요도 높음
#   - 여러 해상도에서 구조적 유사성을 측정
#   - 일반적인 범위: 0~1, 높을수록 좋음
#   - 단일 해상도의 SSIM보다 다중 스케일 특성을 고려
#   - 현재 코드는 유효한 프레임만 사용하여 평균을 계산
#
# invalid_f_count (Invalid Frame Count)
#   - MS-SSIM 계산 결과가 NaN, None, Inf인 프레임 개수
#   - 0이 이상적이며 낮을수록 측정 결과의 신뢰성이 높음
#   - 영상 자체의 화질을 나타내는 지표는 아님
#   - 비정상 프레임 제외로 평균 점수가 편향될 수 있음
#
# SSIM (Structural Similarity Index Measure)   - 중요도 보통
#   - 밝기, 대비, 구조적 유사성을 측정
#   - 일반적인 영상 평가 범위: 0~1, 높을수록 좋음
#   - 0.95 이상 : 매우 높은 구조적 유사성
#   - 0.90 이상 : 높은 구조적 유사성
#   - 0.80 이상 : 비교적 양호한 수준
#   - 1.0       : 구조적으로 동일
#
# PSNR-Y (Peak Signal-to-Noise Ratio, Luminance)    - 중요도 보통
#   - 원본과 압축 영상의 밝기(Y) 성분에 대한 픽셀 오차 측정
#   - 단위: dB, 높을수록 좋음
#   - 40 이상 : 원본에 가까운 수준
#   - 30~40   : 비교적 좋은 화질
#   - 20~30   : 압축 손실이 뚜렷할 수 있음
#   - 20 미만 : 큰 화질 손실
#   - 3 dB 증가하면 평균 제곱 오차(MSE)가 약 절반으로 감소

# NOTE:
#   - 위 화질 구간은 이해를 돕기 위한 대략적인 참고 기준임
#   - 영상 종류, 해상도, 시청 환경에 따라 체감 화질은 달라짐
#   - 절대적인 점수보다 동일 조건에서의 상대 비교가 중요함
#
# ============================================================


import json, math
from pathlib import Path

import numpy as np


def fmt(value, width=10, precision=5):
    if value is None:
        return f"{'N/A':>{width}}"

    return f"{value:{width}.{precision}f}"


for path in sorted(Path("metrics").glob("*_360p.json")):

    name = path.name.removesuffix("_360p.json")

    with open(path) as f:
        native = json.load(f)

    with open(f"metrics/{name}_1080p.json") as f:
        upscale = json.load(f)

    with open(f"metrics/{name}_info.json") as f:
        info = json.load(f)

    native_metrics = native["pooled_metrics"]
    ##
    print("\n")
    print(name)
    # print(native_metrics.get("float_ms_ssim"))
    scores = [
        frame["metrics"].get("float_ms_ssim")
        for frame in native["frames"]
    ]

    invalid = [
        i for i, v in enumerate(scores)
        if v is None or not math.isfinite(v)
    ]

    valid = [
        v for v in scores
        if v is not None and math.isfinite(v)
    ]

    # print(f"Total frames: {len(scores)}")
    # print(f"Valid frames: {len(valid)}")
    # print(f"Invalid frames: {len(invalid)}")
    # print(f"Invalid frame indices: {invalid[:20]}")

    # if valid:
    #     print(f"Valid mean: {sum(valid) / len(valid):.6f}")
    ##


    upscale_metrics = upscale["pooled_metrics"]

    bitrate = float(
        info["streams"][0].get("bit_rate") or "nan"
    ) / 1000

    psnr = native_metrics["psnr_y"]["mean"]
    ssim = native_metrics["float_ssim"]["mean"]
    
    # ms_ssim = native_metrics["float_ms_ssim"]["mean"]
    ##
    ms_ssim_scores = np.array([
    frame["metrics"].get("float_ms_ssim")
        for frame in native["frames"]
    ], dtype=np.float64)

    valid_mask = np.isfinite(ms_ssim_scores)

    ms_ssim = (
        ms_ssim_scores[valid_mask].mean()
        if valid_mask.any()
        else float("nan")
    )

    invalid_count = np.count_nonzero(~valid_mask)
    ##

    vmaf = upscale_metrics["vmaf"]["mean"]
    neg = upscale_metrics["vmaf_neg"]["mean"]

    scores = [
        frame["metrics"]["vmaf"]
        for frame in upscale["frames"]
    ]

    p5 = np.percentile(scores, 5)



    
    print(
    f"{'kbps':>9s} "
    f"{'VMAF':>9s} "
    f"{'NEG':>9s} "
    f"{'P5':>9s}"
    f"{'MS-SSIM':>10s} "
    f"{'invalid_f_count':>15s} "
    f"{'SSIM':>10s} "
    f"{'PSNR-Y':>10s} "
    )

    print(
        f"{bitrate:9.2f} "
        f"{vmaf:9.3f} "
        f"{neg:9.3f} "
        f"{p5:9.3f}"
        f"{fmt(ms_ssim, 10, 5)} "
        f"{invalid_count:15d} "
        f"{ssim:10.5f} "
        f"{psnr:10.3f} "
    )
