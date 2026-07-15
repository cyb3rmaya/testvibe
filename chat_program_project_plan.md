# 가상 채팅 프로그램 프로젝트 계획서

## 1. 프로젝트 개요

콘솔에서 사용자가 메시지를 입력하면 가상 상담원(또는 가상 LLM)이 응답하는 Python 기반 채팅 프로그램을 만든다. 참조 프로젝트와 같이 **실행부**, **데이터 모델**, **비즈니스 로직**을 분리하여 코드의 역할을 명확히 한다.

- 프로젝트명: `simple_chat_program`
- 개발 언어: Python 3.11 이상
- 실행 방식: 콘솔(CLI)
- 초기 응답 방식: 외부 API 없이 규칙 기반 가상 응답
- 확장 방향: 대화 기록 저장, 사용자별 세션, 실제 LLM API 연동

## 2. 목표와 범위

### 초기 버전(MVP) 목표

1. 사용자가 콘솔에서 메시지를 입력한다.
2. 서비스 계층이 입력값을 검증하고 가상 응답을 만든다.
3. 응답 메시지와 사용 모델 정보를 화면에 출력한다.
4. `q` 또는 `quit` 입력 시 프로그램을 종료한다.
5. 핵심 로직을 단위 테스트로 검증한다.

### 초기 버전에서 제외할 항목

- 회원가입·로그인
- 웹 UI 및 실시간 소켓 통신
- 데이터베이스
- 실제 생성형 AI API 호출

## 3. 권장 프로젝트 구조

```text
simple_chat_program/
├── README.md                 # 설치·실행·테스트 방법
├── main.py                   # 프로그램 진입점 및 콘솔 입출력
├── requirements.txt          # 선택 의존성 목록
├── app/
│   ├── __init__.py           # app 패키지 선언
│   ├── models/
│   │   ├── __init__.py       # 모델 패키지 선언 및 공개 모델 관리
│   │   └── chat_message.py   # 요청·응답·대화 기록 데이터 모델
│   └── services/
│       ├── __init__.py       # 서비스 패키지 선언 및 공개 서비스 관리
│       └── chat_service.py   # 검증 및 가상 응답 생성 로직
└── tests/
    ├── __init__.py
    └── test_chat_service.py  # 서비스 계층 단위 테스트
```

## 4. 파일별 책임

| 파일 | 책임 |
| --- | --- |
| `main.py` | 입력 반복, 종료 명령 처리, 예외 메시지 출력, 서비스 호출 |
| `app/models/chat_message.py` | `dataclass`로 요청·응답·대화 기록의 데이터 형태 정의 |
| `app/services/chat_service.py` | 공백 제거, 입력 검증, 응답 생성, 필요 시 대화 이력 관리 |
| `app/models/__init__.py`, `app/services/__init__.py` | 외부에서 사용할 모델·서비스 import를 정리 |
| `tests/test_chat_service.py` | 정상 입력, 빈 입력, 종료와 무관한 서비스 결과 검증 |
| `README.md` | 프로젝트 목적, 실행 방법, 테스트 명령, 향후 확장 안내 |

## 5. 데이터 모델 설계

`app/models/chat_message.py`에 아래 모델을 정의한다.

```python
from dataclasses import dataclass
from datetime import datetime


@dataclass
class RequestChatMessage:
    prompt: str
    user: str
    method: str = "친절하게"


@dataclass
class ResponseChatMessage:
    answer: str
    model: str
    msg: str = "OK"


@dataclass
class ChatHistory:
    user: str
    prompt: str
    answer: str
    created_at: datetime
```

- `RequestChatMessage`: 사용자 입력과 응답 말투 옵션을 전달한다.
- `ResponseChatMessage`: 생성된 답변, 응답 상태, 사용한 가상 모델명을 전달한다.
- `ChatHistory`: 다음 단계에서 대화 내용을 저장할 때 사용한다.

## 6. 서비스 로직 설계

`app/services/chat_service.py`는 화면 출력에 의존하지 않고 채팅 처리만 담당한다.

1. `prompt` 앞뒤 공백을 제거한다.
2. 빈 문자열이면 `ValueError`를 발생시킨다.
3. 간단한 키워드 규칙으로 답변을 생성한다.
   - `안녕`: 인사 응답
   - `도움`, `help`: 사용 가능한 명령 안내
   - 그 외: 입력 문장을 바탕으로 한 기본 가상 응답
4. `ResponseChatMessage` 객체를 반환한다.

권장 함수 구성:

```python
def validate_prompt(prompt: str) -> str: ...
def create_mock_answer(request: RequestChatMessage) -> str: ...
def create_chat_message(request: RequestChatMessage) -> ResponseChatMessage: ...
```

## 7. 콘솔 동작 흐름

```text
프로그램 시작
  → 사용자의 메시지 입력
  → 종료 명령인지 확인(q, quit)
  → RequestChatMessage 생성
  → create_chat_message 호출
  → 응답 출력
  → 다음 메시지 입력
```

오류가 발생해도 프로그램 전체를 종료하지 않고, 오류 내용을 안내한 뒤 다음 입력을 받는다.

```text
메시지:    
오류: 메시지를 비워 둘 수 없습니다.
```

## 8. 구현 단계

### 1단계: 기본 골격 생성

- 폴더와 빈 파일을 위 구조대로 만든다.
- 각 패키지(`app`, `models`, `services`)에 `__init__.py`를 추가해 import가 가능하게 한다.
- README에 실행 명령을 작성한다.

완료 기준: `python main.py` 실행 시 프로그램 시작 메시지가 보인다.

### 2단계: 모델 작성

- `RequestChatMessage`, `ResponseChatMessage`를 `dataclass`로 작성한다.
- 기본값(`method`, `msg`)을 지정한다.

완료 기준: 요청과 응답 객체를 코드에서 생성할 수 있다.

### 3단계: 가상 채팅 서비스 작성

- 입력값 검증 함수를 작성한다.
- 키워드 기반 `create_mock_answer`를 작성한다.
- 서비스 결과를 `ResponseChatMessage`로 감싸 반환한다.

완료 기준: 유효한 메시지는 응답 객체를 반환하고, 공백 메시지는 `ValueError`가 발생한다.

### 4단계: 콘솔 인터페이스 연결

- `main.py`의 반복문에서 메시지를 받는다.
- `q`, `quit` 명령을 처리한다.
- `ValueError`를 잡아 사용자 친화적 오류로 출력한다.
- 응답의 상태, 모델, 답변을 일정한 형식으로 출력한다.

완료 기준: 여러 번 대화한 뒤 정상 종료할 수 있다.

### 5단계: 테스트 작성

- 정상 메시지의 응답 상태와 모델명을 확인한다.
- `안녕`과 도움말 키워드의 응답을 확인한다.
- 빈 문자열과 공백 문자열이 예외를 내는지 확인한다.

실행 명령:

```powershell
python -m pytest
```

완료 기준: 모든 테스트가 통과한다.

### 6단계: 문서화 및 정리

- README에 설치, 실행, 종료 명령, 테스트 방법을 반영한다.
- 함수·클래스에 짧은 docstring을 추가한다.
- 실행 예시를 README에 추가한다.

## 9. 테스트 시나리오

| 구분 | 입력 | 기대 결과 |
| --- | --- | --- |
| 일반 대화 | `오늘 기분은 어때?` | 기본 가상 응답 반환 |
| 인사 | `안녕` | 인사 메시지 반환 |
| 도움말 | `help` | 명령 안내 메시지 반환 |
| 앞뒤 공백 | `  안녕  ` | 공백 제거 후 정상 응답 |
| 빈 입력 | `` 또는 공백 | 오류 안내, 프로그램은 계속 실행 |
| 종료 | `q`, `quit` | 종료 인사 후 프로그램 종료 |

## 10. 향후 확장 계획

1. **대화 이력**: `ChatHistory` 목록을 메모리에 유지하고 `history` 명령으로 출력한다.
2. **파일 저장**: JSON 파일에 사용자별 대화를 저장·불러온다.
3. **설정 분리**: 모델명, 기본 사용자 ID, 저장 경로를 `.env` 또는 설정 파일로 이동한다.
4. **실제 AI 연동**: `app/services/llm_service.py`에 API 클라이언트를 추가하고 가상 응답 함수를 교체한다.
5. **웹 전환**: 서비스·모델 계층은 유지한 채 FastAPI 또는 Streamlit UI를 추가한다.

## 11. 완료 정의

아래 조건을 모두 만족하면 초기 프로젝트를 완료로 판단한다.

- 제안한 폴더 구조가 생성되어 있다.
- 콘솔에서 질문, 오류 처리, 종료가 동작한다.
- 데이터 모델과 채팅 로직이 `main.py`에서 분리되어 있다.
- `pytest` 테스트가 모두 통과한다.
- README만 읽고 다른 개발자가 실행할 수 있다.
