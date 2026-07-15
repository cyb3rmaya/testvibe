# 가상 채팅 프로그램

콘솔에서 메시지를 입력하면 간단한 규칙에 따라 응답을 반환하는 Python 학습용 채팅 프로그램입니다. 화면 입출력, 데이터 모델, 채팅 로직을 분리해 작은 프로젝트의 기본 구조를 익히는 데 목적이 있습니다.

## 주요 기능

- 콘솔에서 반복적으로 메시지 입력
- `안녕`이 포함된 입력에 인사 응답
- `도움` 또는 `help` 입력에 사용법 안내
- 그 외 메시지에 기본 가상 응답
- 빈 메시지 입력 시 오류 안내 후 계속 실행
- `q` 또는 `quit` 입력 시 안전하게 종료

## 프로젝트 구조

```text
.
├── main.py                         # 프로그램 진입점 및 콘솔 입출력
├── requirements.txt                # 테스트 의존성
├── app/
│   ├── __init__.py
│   ├── models/
│   │   ├── __init__.py
│   │   └── chat_message.py          # 요청·응답·대화 이력 데이터 모델
│   └── services/
│       ├── __init__.py
│       └── chat_service.py          # 입력 검증 및 가상 응답 생성
└── tests/
    ├── __init__.py
    └── test_chat_service.py         # 서비스 계층 단위 테스트
```

## 요구 사항

- Python 3.11 이상 권장
- 테스트 실행 시 `pytest` (아래 설치 과정에서 함께 설치)

## 가상환경 생성 및 실행

프로젝트마다 독립된 패키지 환경을 사용하기 위해 가상환경을 먼저 만듭니다. 프로젝트 최상위 폴더에서 아래 명령을 순서대로 실행합니다.

```powershell
# 1. 가상환경 폴더(.venv)를 생성합니다.
python -m venv .venv

# 2. 생성한 가상환경을 현재 PowerShell에서 활성화합니다.
.\.venv\Scripts\Activate.ps1

# 3. 테스트에 필요한 패키지를 설치합니다.
python -m pip install -r requirements.txt

# 4. 채팅 프로그램을 실행합니다.
python main.py
```

Python 실행 명령이 환경에 따라 `py`인 경우, 첫 번째 명령은 아래처럼 입력할 수 있습니다.

```powershell
py -m venv .venv
```

가상환경이 활성화되면 터미널 앞에 `(.venv)`가 표시됩니다. 작업을 마치고 가상환경을 종료하려면 아래 명령을 입력합니다.

```powershell
deactivate
```

> PowerShell에서 스크립트 실행 제한 오류가 발생하면, 현재 터미널에서만 아래 명령을 한 번 실행한 후 다시 활성화합니다.
>
> ```powershell
> Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
> ```

## 사용 예시

```text
가상 채팅 프로그램입니다. 종료하려면 q 또는 quit를 입력하세요.
메시지: 안녕하세요
응답 [mock-chat-model-v1 | OK]: 안녕하세요! 무엇을 도와드릴까요?

메시지: help
응답 [mock-chat-model-v1 | OK]: 메시지를 입력하면 답변합니다. q 또는 quit를 입력하면 종료합니다.

메시지:
오류: 메시지를 비워 둘 수 없습니다.

메시지: q
채팅을 종료합니다. 이용해 주셔서 감사합니다.
```

## 종료 명령

| 입력 | 동작 |
| --- | --- |
| `q` | 프로그램 종료 |
| `quit` | 프로그램 종료 |
| `Ctrl+C` | 프로그램 종료 |

`q`, `quit`은 대소문자와 앞뒤 공백을 구분하지 않습니다.

## 테스트

가상환경을 활성화하고 의존성을 설치한 뒤 테스트를 실행합니다.

```powershell
python -m pytest
```

테스트는 일반 메시지, 인사, 도움말, 빈 입력 검증을 다룹니다.

## 코드 구조와 역할

`main.py`는 입력과 출력만 담당합니다. 채팅에 필요한 데이터 형태는 `app/models`에, 입력 검증 및 응답 생성 로직은 `app/services`에 둡니다. 이 분리를 유지하면 이후 웹 화면이나 실제 AI API를 추가해도 핵심 로직을 재사용하기 쉽습니다.

## 확장 아이디어

1. `history` 명령으로 현재 대화 이력을 보여 주기
2. 대화 내용을 JSON 파일로 저장하고 불러오기
3. 사용자 ID별 대화 세션 분리
4. `app/services/llm_service.py`를 추가해 실제 LLM API 연동
5. FastAPI 또는 Streamlit 기반 웹 인터페이스 추가
