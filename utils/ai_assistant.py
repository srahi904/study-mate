from utils.local_ai import local_answer_question, local_run_study_tool


def ask_pdf_question(
    pages: list[dict],
    question: str,
    chat_history: list[dict] | None = None,
) -> str:
    """Answer a user question using the built-in offline Local AI engine."""
    return local_answer_question(pages, question)


def run_study_tool(
    pages: list[dict],
    tool_name: str,
) -> str:
    """Run a preset AI study/summary tool using the built-in offline Local AI engine."""
    return local_run_study_tool(pages, tool_name)
