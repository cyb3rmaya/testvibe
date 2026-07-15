"""입력 검증과 규칙 기반 가상 채팅 응답을 처리합니다.

이 파일은 콘솔 출력에 직접 의존하지 않습니다. 따라서 웹 프로그램으로 바꾸어도
동일한 서비스 함수를 재사용할 수 있습니다.
"""

# 서비스의 입력과 반환값에 사용할 데이터 모델을 가져옵니다.
from app.models import RequestChatMessage, ResponseChatMessage


# 현재 응답을 만드는 가상 모델의 이름입니다.
MODEL_NAME = "mock-chat-model-v1"


def validate_prompt(prompt: str) -> str:
    """입력의 앞뒤 공백을 지우고 비어 있으면 예외를 발생시킵니다."""
    # strip()은 문자열의 앞뒤 공백, 탭, 줄바꿈을 제거합니다.
    cleaned_prompt = prompt.strip()
    # 빈 문자열은 채팅 질문으로 사용할 수 없으므로 호출자에게 오류를 알립니다.
    if not cleaned_prompt:
        raise ValueError("메시지를 비워 둘 수 없습니다.")
    # 서비스의 다른 함수는 공백이 정리된 문자열을 사용합니다.
    return cleaned_prompt


def create_mock_answer(request: RequestChatMessage) -> str:
    """키워드에 따라 간단한 가상 채팅 답변을 만듭니다."""
    # lower()로 영어 대소문자를 통일해 HELP와 help를 같은 방식으로 처리합니다.
    prompt = request.prompt.lower()

    # 인사 키워드가 있으면 가장 먼저 인사 답변을 반환합니다.
    if "안녕" in prompt:
        return "안녕하세요! 무엇을 도와드릴까요?"
    # 도움말 키워드는 한국어와 영어 모두 지원합니다.
    if "도움" in prompt or "help" in prompt:
        return "메시지를 입력하면 답변합니다. q 또는 quit를 입력하면 종료합니다."
    # 정해진 키워드가 없으면 입력 문장과 말투 옵션을 포함한 기본 답변을 만듭니다.
    return f"'{request.prompt}'에 대해 {request.method} 답변드릴게요. 좋은 질문입니다!"


def create_chat_message(request: RequestChatMessage) -> ResponseChatMessage:
    """요청을 검증하고 답변을 포함한 응답 객체를 반환합니다."""
    # 공백 정리와 빈 입력 검증을 먼저 수행합니다. 빈 입력이면 여기서 ValueError가 발생합니다.
    cleaned_prompt = validate_prompt(request.prompt)
    # 원본 요청 객체를 바꾸지 않기 위해, 정리된 입력으로 새 요청 객체를 만듭니다.
    cleaned_request = RequestChatMessage(
        prompt=cleaned_prompt,
        user=request.user,
        method=request.method,
    )
    # 답변 문자열과 모델명을 ResponseChatMessage 하나에 담아 호출자에게 돌려줍니다.
    return ResponseChatMessage(
        answer=create_mock_answer(cleaned_request),
        model=MODEL_NAME,
    )
