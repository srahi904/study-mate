import html
import re
import streamlit as st


def format_file_size(num_bytes: int) -> str:
    """Format byte size into a compact human-readable string."""
    if num_bytes < 1024:
        return f"{num_bytes} B"
    if num_bytes < 1024 * 1024:
        return f"{num_bytes / 1024:.1f} KB"
    return f"{num_bytes / (1024 * 1024):.2f} MB"


def highlight_text(raw_text: str, query: str) -> str:
    """Escape HTML in extracted text and highlight keyword matches safely."""
    escaped = html.escape(raw_text)
    if not query:
        return escaped
    pattern = re.compile(re.escape(html.escape(query)), re.IGNORECASE)
    return pattern.sub(lambda m: f'<mark class="search-hit">{m.group(0)}</mark>', escaped)


def render_hero() -> None:
    """Render the top hero bubble card."""
    st.markdown(
        """
        <section class="hero-bubble">
            <div class="hero-pill">
                <span class="hero-dot" aria-hidden="true"></span>
                <span>Intelligent Document Workspace</span>
            </div>
            <div class="hero-title">AI PDF Reader</div>
            <div class="hero-subtitle">
                Drop in any PDF to extract clean, page-indexed text inside a calm, distraction-free workspace.
            </div>
        </section>
        """,
        unsafe_allow_html=True,
    )


def render_status_bubble(message: str, pills: list[str]) -> None:
    """Render a frosted status pill bar with metadata chips."""
    safe_msg = html.escape(message)
    pills_html = "".join(f'<span class="meta-pill">{html.escape(p)}</span>' for p in pills)
    st.markdown(
        f"""
        <div class="status-bubble" role="status">
            <span>{safe_msg}</span>
            <div class="meta-pills">{pills_html}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_page_jump_pills(pages: list[dict]) -> None:
    """Render clickable anchor pills for jumping to any extracted page."""
    if len(pages) <= 1:
        return
    links = "".join(
        f'<a class="page-jump-pill" href="#pdf-page-{p["page"]}">P{p["page"]}</a>'
        for p in pages
    )
    st.markdown(
        f"""
        <nav class="page-jump-bar" aria-label="Jump to page">
            <span class="page-jump-label">Jump to:</span>
            {links}
        </nav>
        """,
        unsafe_allow_html=True,
    )


def render_page_bubble(page_data: dict, search_query: str = "") -> None:
    """Render a single page inside a unified glassmorphic bubble card."""
    page_number = page_data["page"]
    raw_text = page_data["text"]
    trimmed = raw_text.strip()
    word_count = len(trimmed.split()) if trimmed else 0
    mode_label = "Markdown" if page_data.get("mode") == "markdown" else "Text"

    body_html = (
        highlight_text(trimmed, search_query)
        if trimmed
        else '<span class="page-empty">No extractable text found on this page.</span>'
    )

    st.markdown(
        f"""
        <article class="page-bubble" id="pdf-page-{page_number}">
            <header class="page-bubble-top">
                <span class="page-badge">Page {page_number}</span>
                <div class="page-stats">
                    <span class="page-stat-chip">{mode_label}</span>
                    <span class="page-stat-chip">{word_count:,} words</span>
                    <span class="page-stat-chip">{len(raw_text):,} chars</span>
                </div>
            </header>
            <div class="page-bubble-body">{body_html}</div>
        </article>
        """,
        unsafe_allow_html=True,
    )


def render_ai_result_bubble(title: str, content: str) -> None:
    """Render an AI study tool output inside a styled glassmorphic bubble."""
    safe_title = html.escape(title)
    st.markdown(
        f"""
        <div class="ai-bubble">
            <div class="page-bubble-top">
                <span class="page-badge">✨ {safe_title}</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.markdown(content)
