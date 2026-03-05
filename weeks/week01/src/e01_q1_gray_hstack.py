import sys  # 프로그램 중단(exit)을 위해 sys 모듈을 사용합니다.
from pathlib import Path  # 운영체제와 무관하게 경로를 다루기 위해 Path를 사용합니다.

import cv2 as cv  # OpenCV를 cv 별칭으로 임포트합니다.
import numpy as np  # 배열 결합(np.hstack)을 위해 NumPy를 임포트합니다.


BASE_DIR = Path(__file__).resolve().parents[1]  # 현재 파일 기준으로 week01 폴더 경로를 계산합니다.
RAW_DIR = BASE_DIR / "data" / "raw"  # 원본 이미지가 들어있는 raw 폴더 경로를 지정합니다.


def show_original_and_gray(image_path: Path) -> None:  # 이미지 1장을 원본/그레이스케일 나란히 보여주는 함수입니다.
    img = cv.imread(str(image_path))  # 이미지 파일을 BGR 형식으로 읽어옵니다.
    if img is None:  # 파일을 읽지 못한 경우를 검사합니다.
        print(f"이미지를 불러올 수 없습니다: {image_path}")  # 실패한 파일 경로를 출력합니다.
        sys.exit(1)  # 과제 요구사항 처리 실패 시 프로그램을 종료합니다.

    gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)  # BGR 컬러 이미지를 그레이스케일로 변환합니다.
    gray_bgr = cv.cvtColor(gray, cv.COLOR_GRAY2BGR)  # np.hstack을 위해 1채널 gray를 3채널 BGR로 변환합니다.
    merged = np.hstack((img, gray_bgr))  # 원본과 변환 이미지를 가로 방향으로 연결합니다.

    window_name = f"Q1 - {image_path.stem} (original | gray)"  # 창 제목에 파일명을 포함합니다.
    cv.imshow(window_name, merged)  # 결합된 결과를 화면 창에 표시합니다.
    cv.waitKey(0)  # 아무 키가 눌릴 때까지 창을 유지합니다.
    cv.destroyWindow(window_name)  # 현재 이미지용 창만 닫습니다.


show_original_and_gray(RAW_DIR / "soccer.jpg")  # soccer 이미지에 대해 요구 기능을 수행합니다.
show_original_and_gray(RAW_DIR / "girl_laughing.jpg")  # girl_laughing 이미지에 대해 요구 기능을 수행합니다.
cv.destroyAllWindows()  # 남아 있을 수 있는 모든 OpenCV 창을 정리합니다.
