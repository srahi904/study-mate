from utils.local_ai import (
    generate_interactive_quiz,
    local_answer_question,
    local_explain_concept,
    local_run_study_tool,
)


def ask_pdf_question(
    pages: list[dict],
    question: str,
    filename: str = "document.pdf",
    docs_map: dict[str, list[dict]] | None = None,
) -> str:
    """Answer a user question grounded in the uploaded PDF(s) with file & page citations."""
    return local_answer_question(pages, question, filename=filename, docs_map=docs_map)


def explain_pdf_concept(
    pages: list[dict],
    concept: str,
    filename: str = "document.pdf",
    docs_map: dict[str, list[dict]] | None = None,
) -> str:
    """Explain a concept in simple words with examples from the uploaded PDF(s)."""
    return local_explain_concept(pages, concept, filename=filename, docs_map=docs_map)


def run_study_tool(
    pages: list[dict],
    tool_name: str,
    filename: str = "document.pdf",
) -> str:
    """Run a preset AI study/summary tool using the built-in offline Local AI engine."""
    return local_run_study_tool(pages, tool_name, filename=filename)


def create_interactive_quiz(
    pages: list[dict],
    filename: str = "document.pdf",
    num_questions: int = 5,
) -> list[dict]:
    """Generate structured MCQ objects for interactive quiz mode."""
    return generate_interactive_quiz(pages, filename=filename, num_questions=num_questions)
