import sys  # 오류 상황에서 프로그램 종료를 위해 sys를 사용합니다.
from pathlib import Path  # 파일 경로 처리를 위해 Path를 사용합니다.

import cv2 as cv  # OpenCV 모듈을 cv 이름으로 사용합니다.


BASE_DIR = Path(__file__).resolve().parents[1]  # 현재 파일 기준 week01 폴더 경로를 계산합니다.
IMG_PATH = BASE_DIR / "data" / "raw" / "girl_laughing.jpg"  # 실습 2번에 사용할 이미지 경로를 지정합니다.

drawing = False  # 현재 드래그로 그리는 중인지 여부를 저장합니다.
brush_size = 5  # 요구사항의 초기 붓 크기 5를 설정합니다.
brush_color = (255, 0, 0)  # 기본 붓 색상을 파란색(BGR)으로 설정합니다.
canvas = None  # 실제 그림이 그려질 이미지 객체를 나중에 할당합니다.


def draw_circle(event, x, y, flags, param):  # 마우스 이벤트마다 호출되는 콜백 함수입니다.
    global drawing, brush_color, brush_size, canvas  # 콜백 안에서 전역 상태값을 수정하기 위해 global을 선언합니다.

    if event == cv.EVENT_LBUTTONDOWN:  # 마우스 왼쪽 버튼을 누른 순간을 처리합니다.
        drawing = True  # 드래그 그리기 상태를 시작합니다.
        brush_color = (255, 0, 0)  # 좌클릭은 파란색(BGR)으로 지정합니다.
        cv.circle(canvas, (x, y), brush_size, brush_color, -1)  # 현재 좌표에 채워진 원을 그립니다.
    elif event == cv.EVENT_RBUTTONDOWN:  # 마우스 오른쪽 버튼을 누른 순간을 처리합니다.
        drawing = True  # 드래그 그리기 상태를 시작합니다.
        brush_color = (0, 0, 255)  # 우클릭은 빨간색(BGR)으로 지정합니다.
        cv.circle(canvas, (x, y), brush_size, brush_color, -1)  # 현재 좌표에 채워진 원을 그립니다.
    elif event == cv.EVENT_MOUSEMOVE and drawing:  # 마우스를 움직이는 동안이고 그리기 상태일 때 처리합니다.
        cv.circle(canvas, (x, y), brush_size, brush_color, -1)  # 이동 경로를 따라 원을 계속 그려 연속 붓질 효과를 냅니다.
    elif event in (cv.EVENT_LBUTTONUP, cv.EVENT_RBUTTONUP):  # 왼쪽/오른쪽 버튼을 놓았을 때를 처리합니다.
        drawing = False  # 드래그 그리기 상태를 종료합니다.


canvas = cv.imread(str(IMG_PATH))  # 배경이 될 이미지를 읽어옵니다.
if canvas is None:  # 이미지가 비정상 경로 등으로 읽히지 않았는지 검사합니다.
    print(f"이미지를 불러올 수 없습니다: {IMG_PATH}")  # 실패 원인을 경로와 함께 출력합니다.
    sys.exit(1)  # 정상 진행이 불가능하므로 프로그램을 종료합니다.

window_name = "Q2 - Paint on girl_laughing.jpg"  # 창 제목 문자열을 정의합니다.
cv.namedWindow(window_name)  # 결과를 표시할 OpenCV 창을 생성합니다.
cv.setMouseCallback(window_name, draw_circle)  # 해당 창에 마우스 콜백 함수를 연결합니다.

while True:  # 사용자가 q를 누를 때까지 반복 루프를 유지합니다.
    display = canvas.copy()  # 화면 표시용 복사본을 만들어 텍스트를 덧그립니다.
    cv.putText(  # 현재 붓 크기와 조작 키를 화면에 안내문으로 표시합니다.
        display,  # 텍스트를 그릴 대상 이미지를 지정합니다.
        f"Brush size: {brush_size}  (+/-), q: quit",  # 동적으로 바뀌는 붓 크기 정보를 문자열로 만듭니다.
        (10, 30),  # 텍스트 시작 좌표를 지정합니다.
        cv.FONT_HERSHEY_SIMPLEX,  # OpenCV 기본 폰트를 사용합니다.
        0.8,  # 글자 크기(scale)를 지정합니다.
        (255, 255, 255),  # 흰색(BGR) 텍스트 색상을 지정합니다.
        2,  # 글자 두께를 지정합니다.
        cv.LINE_AA,  # 안티앨리어싱 라인 타입을 지정합니다.
    )  # putText 호출을 마칩니다.
    cv.imshow(window_name, display)  # 현재 프레임(안내 텍스트 포함)을 창에 출력합니다.

    key = cv.waitKey(1) & 0xFF  # 1ms 대기하며 키 입력을 받고 하위 8비트 키코드만 사용합니다.
    if key in (ord("+"), ord("=")):  # + 키(또는 같은 키 위치의 =) 입력을 처리합니다.
        brush_size = min(15, brush_size + 1)  # 붓 크기를 1 증가시키되 최대 15를 넘지 않게 제한합니다.
        print(f"Brush size: {brush_size}")  # 변경된 붓 크기를 콘솔에 출력합니다.
    elif key in (ord("-"), ord("_")):  # - 키(또는 같은 키 위치의 _) 입력을 처리합니다.
        brush_size = max(1, brush_size - 1)  # 붓 크기를 1 감소시키되 최소 1보다 작아지지 않게 제한합니다.
        print(f"Brush size: {brush_size}")  # 변경된 붓 크기를 콘솔에 출력합니다.
    elif key == ord("q"):  # q 키 입력 여부를 확인합니다.
        break  # 종료 조건이 충족되면 루프를 빠져나옵니다.

cv.destroyAllWindows()  # 프로그램 종료 전에 열린 창을 모두 닫아 자원을 정리합니다.
