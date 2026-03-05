# Computer Vision Workspace (OpenCV)

주차별 실습 결과를 분리해 관리하고, 각 주차 폴더 링크로 제출하기 위한 구조입니다.

## 1) 환경 설치

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 2) 주차별 구조

각 주차는 `weeks/weekXX` 아래에 독립적으로 관리합니다.

```text
weeks/
  _template/
  week01/
    src/
    data/raw/
    data/processed/
    models/
    outputs/
    notebooks/
```

## 3) 실행 예시

```bash
python weeks/week01/src/main.py
python weeks/week01/src/soccer.py
```

## 4) 새 주차 시작 방법

```bash
cp -R weeks/_template weeks/week02
```

필요한 코드와 데이터만 `week02`에 넣어서 관리하면, 해당 주차 폴더 링크 제출 시 범위를 명확히 유지할 수 있습니다.
