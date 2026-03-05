import sys  # 오류 시 프로그램 종료를 위해 sys 모듈을 사용합니다.
from pathlib import Path  # 파일 경로를 안정적으로 처리하기 위해 Path를 사용합니다.

import cv2 as cv  # OpenCV를 cv 이름으로 임포트합니다.


BASE_DIR = Path(__file__).resolve().parents[1]  # 현재 파일 기준 week01 폴더 경로를 계산합니다.
IMG_PATH = BASE_DIR / "data" / "raw" / "soccer.jpg"  # ROI 선택 대상 원본 이미지 경로를 지정합니다.
OUT_PATH = BASE_DIR / "outputs" / "roi_soccer.jpg"  # s 키 입력 시 ROI를 저장할 출력 파일 경로를 지정합니다.

dragging = False  # 마우스로 드래그 선택 중인지 여부를 나타내는 상태값입니다.
start_x, start_y = -1, -1  # 드래그 시작 좌표를 저장할 변수입니다.
current = None  # 드래그 시 사각형을 덧그려 표시할 현재 화면 이미지입니다.
origin = None  # 원본 이미지를 보존하기 위한 변수입니다.
roi = None  # 현재 선택된 ROI(잘라낸 영역)를 저장할 변수입니다.


def on_mouse(event, x, y, flags, param):  # 마우스 이벤트 처리 콜백 함수입니다.
    global dragging, start_x, start_y, current, origin, roi  # 콜백 안에서 상태값을 수정하기 위해 전역 변수를 선언합니다.

    if event == cv.EVENT_LBUTTONDOWN:  # 왼쪽 버튼을 누른 시점을 처리합니다.
        dragging = True  # 드래그 선택을 시작 상태로 변경합니다.
        start_x, start_y = x, y  # 시작 좌표를 저장합니다.
    elif event == cv.EVENT_MOUSEMOVE and dragging:  # 드래그 중 마우스 이동 이벤트를 처리합니다.
        current = origin.copy()  # 매 프레임 원본을 복사해 이전 사각형 흔적이 남지 않도록 합니다.
        cv.rectangle(current, (start_x, start_y), (x, y), (0, 255, 0), 2)  # 현재 드래그 범위를 초록 사각형으로 시각화합니다.
    elif event == cv.EVENT_LBUTTONUP:  # 왼쪽 버튼을 놓는 순간을 처리합니다.
        dragging = False  # 드래그 선택을 종료 상태로 변경합니다.
        current = origin.copy()  # 확정 사각형을 다시 깨끗한 원본 위에 그리기 위해 복사본을 만듭니다.
        cv.rectangle(current, (start_x, start_y), (x, y), (0, 255, 0), 2)  # 최종 선택 범위를 사각형으로 표시합니다.

        x1, x2 = sorted((start_x, x))  # 좌우 방향이 바뀌어 드래그되어도 정상 ROI가 되도록 x 좌표를 정렬합니다.
        y1, y2 = sorted((start_y, y))  # 상하 방향이 바뀌어 드래그되어도 정상 ROI가 되도록 y 좌표를 정렬합니다.

        if x2 > x1 and y2 > y1:  # 너비/높이가 0보다 큰 유효 사각형인지 확인합니다.
            roi = origin[y1:y2, x1:x2].copy()  # NumPy 슬라이싱으로 ROI를 잘라 복사합니다.
            cv.imshow("Q3 - ROI", roi)  # 선택된 ROI를 별도 창에 출력합니다.
        else:  # 유효하지 않은 선택(점/선 수준)인 경우를 처리합니다.
            roi = None  # 저장 가능한 ROI가 없음을 명시합니다.


origin = cv.imread(str(IMG_PATH))  # 원본 이미지를 파일에서 읽어옵니다.
if origin is None:  # 이미지 로딩 성공 여부를 확인합니다.
    print(f"이미지를 불러올 수 없습니다: {IMG_PATH}")  # 실패 경로를 사용자에게 알려줍니다.
    sys.exit(1)  # 더 진행할 수 없으므로 프로그램을 종료합니다.

current = origin.copy()  # 초기 표시 이미지를 원본 복사본으로 설정합니다.
window_name = "Q3 - Select ROI on soccer.jpg"  # 메인 창 제목 문자열을 지정합니다.
cv.namedWindow(window_name)  # 메인 창을 생성합니다.
cv.setMouseCallback(window_name, on_mouse)  # 메인 창에 마우스 콜백 함수를 연결합니다.

while True:  # 사용자가 종료할 때까지 반복 루프를 유지합니다.
    cv.imshow(window_name, current)  # 현재 화면(사각형 포함 가능)을 메인 창에 보여줍니다.
    key = cv.waitKey(1) & 0xFF  # 키 입력을 짧게 대기하며 읽고 하위 8비트만 사용합니다.

    if key == ord("r"):  # r 키가 눌렸는지 확인합니다.
        current = origin.copy()  # 화면을 원본 상태로 되돌립니다.
        roi = None  # 기존에 선택된 ROI를 초기화합니다.
        try:  # ROI 창이 열려 있는 경우를 대비해 예외 안전하게 닫기를 시도합니다.
            cv.destroyWindow("Q3 - ROI")  # ROI 미리보기 창을 닫습니다.
        except cv.error:  # ROI 창이 없는 경우 발생 가능한 OpenCV 예외를 처리합니다.
            pass  # 창이 없는 경우 무시하고 계속 진행합니다.
        print("ROI 선택이 초기화되었습니다.")  # 리셋 완료 메시지를 콘솔에 출력합니다.
    elif key == ord("s"):  # s 키가 눌렸는지 확인합니다.
        if roi is None:  # 아직 유효한 ROI가 없는 상태인지 검사합니다.
            print("저장할 ROI가 없습니다. 먼저 ROI를 선택하세요.")  # 저장 불가 이유를 안내합니다.
        else:  # 저장 가능한 ROI가 있는 경우를 처리합니다.
            OUT_PATH.parent.mkdir(exist_ok=True)  # outputs 폴더가 없으면 생성합니다.
            cv.imwrite(str(OUT_PATH), roi)  # 선택된 ROI를 파일로 저장합니다.
            print(f"ROI 저장 완료: {OUT_PATH}")  # 저장 경로를 포함한 완료 메시지를 출력합니다.
    elif key == ord("q"):  # q 키가 눌렸는지 확인합니다.
        break  # 종료 조건이므로 반복 루프를 빠져나옵니다.

cv.destroyAllWindows()  # 프로그램 종료 시 열린 모든 창을 닫습니다.
