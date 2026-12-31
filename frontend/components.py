import html
import re
import streamlit as st
from ui.cat import cat_img_html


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


def render_sidebar_wordmark() -> None:
    """Render the minimal sidebar wordmark."""
    st.markdown(
        '<div class="sm-wordmark">'
        '<span class="sm-wordmark-badge">S</span>'
        '<span class="sm-wordmark-text">AI StudyMate</span>'
        "</div>",
        unsafe_allow_html=True,
    )


def render_sidebar_file_card(filename: str, size_label: str, page_count: int) -> None:
    """Render compact active file metadata card in sidebar."""
    st.markdown(
        f'<div class="sm-file-card">'
        f'<div class="sm-file-top">'
        f'<span class="sm-file-dot"></span>'
        f'<div class="sm-file-name">{html.escape(filename)}</div>'
        f'</div>'
        f'<div class="sm-file-meta">{html.escape(size_label)} · {page_count} pages</div>'
        f"</div>",
        unsafe_allow_html=True,
    )


def render_slim_header(filename: str, status_label: str = "Ready") -> None:
    """Render the sticky header with the waving doodle cat."""
    cat_html = cat_img_html("waving", size=42, alt="Waving StudyMate cat")
    st.markdown(
        f'<header class="sm-header">'
        f'<div class="sm-header-left">'
        f'{cat_html}'
        f'<div class="sm-breadcrumb">'
        f'<span class="sm-breadcrumb-label">Active document</span>'
        f'<span class="sm-breadcrumb-sep">/</span>'
        f'<span class="sm-breadcrumb-file">{html.escape(filename)}</span>'
        f"</div>"
        f"</div>"
        f'<span class="sm-status-pill"><span class="sm-status-dot"></span>{html.escape(status_label)}</span>'
        f"</header>",
        unsafe_allow_html=True,
    )


def render_tab_banner(pose: str, title: str, subtitle: str, tone: str = "sky") -> None:
    """Render a compact pastel tab banner with the doodle cat in its matching pose."""
    cat_html = cat_img_html(pose, size=54, alt=f"StudyMate cat {pose}")
    st.markdown(
        f'<div class="sm-tab-banner tab-{html.escape(tone)}">'
        f'{cat_html}'
        f'<div>'
        f'<div class="sm-doodle-underline" style="font-size:1.02rem;color:#2B251D;">{html.escape(title)} '
        f'<span class="sm-doodle-marks">✦</span></div>'
        f'<div style="font-size:0.8rem;color:#6E6151;margin-top:0.2rem;">{html.escape(subtitle)}</div>'
        f'</div>'
        f'</div>',
        unsafe_allow_html=True,
    )


def render_page_jump_pills(pages: list[dict]) -> None:
    """Render clickable anchor pills (All pages + Page N)."""
    if len(pages) <= 1:
        return
    all_chip = '<a class="page-jump-pill active" href="#top">All pages</a>'
    links = "".join(
        f'<a class="page-jump-pill" href="#pdf-page-{p["page"]}">Page {p["page"]}</a>'
        for p in pages
    )
    st.markdown(
        f'<nav class="page-jump-bar" aria-label="Jump to page">{all_chip}{links}</nav>',
        unsafe_allow_html=True,
    )


def _page_bubble_html(page_data: dict, search_query: str = "", index: int = 0) -> str:
    """Build HTML for a single page card with staggered pop-in."""
    page_number = page_data["page"]
    raw_text = page_data["text"]
    trimmed = raw_text.strip()
    delay_ms = min(index, 5) * 30
    first_line = next((ln.strip() for ln in trimmed.splitlines() if ln.strip()), f"Page {page_number}")
    title_preview = first_line[:68] + ("…" if len(first_line) > 68 else "")
    body_html = (
        highlight_text(trimmed, search_query)
        if trimmed
        else '<span style="color:#6F6E69;font-style:italic;">No extractable text found on this page.</span>'
    )
    return (
        f'<article class="sm-card" id="pdf-page-{page_number}" style="animation-delay:{delay_ms}ms;">'
        f'<div class="page-card-head">'
        f'<span class="page-card-title">{html.escape(title_preview)}</span>'
        f'<span class="page-card-meta">p. {page_number}</span>'
        f"</div>"
        f'<div class="page-card-body">{body_html}</div>'
        f"</article>"
    )


def render_page_bubble(page_data: dict, search_query: str = "", index: int = 0) -> None:
    """Render a single page inside a clean cream-glass card with staggered pop-in."""
    st.markdown(_page_bubble_html(page_data, search_query, index=index), unsafe_allow_html=True)


def render_page_bubbles_batch(pages: list[dict], search_query: str = "") -> None:
    """Render all page cards in a single DOM update for fast multi-page rendering."""
    if not pages:
        return
    st.markdown(
        "".join(_page_bubble_html(p, search_query, index=idx) for idx, p in enumerate(pages)),
        unsafe_allow_html=True,
    )


def render_chat_bubble(role: str, content: str) -> None:
    """Render user (right jelly dark pill) or assistant (left cream-white card) bubble."""
    safe = html.escape(content).replace("\n", "<br/>")
    if role == "user":
        st.markdown(
            f'<div class="chat-row-user"><div class="chat-bubble-user">{safe}</div></div>',
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            f'<div class="chat-row-assistant"><div class="chat-bubble-assistant">{safe}</div></div>',
            unsafe_allow_html=True,
        )


def render_flashcards(cards: list[dict]) -> None:
    """Render tactile flip-style study flashcards in a responsive grid."""
    if not cards:
        st.markdown('<div class="chat-empty-state">No flashcards generated yet.</div>', unsafe_allow_html=True)
        return

    items_html = []
    for idx, card in enumerate(cards, start=1):
        front = html.escape(str(card.get("front") or card.get("question") or ""))
        back = html.escape(str(card.get("back") or card.get("answer") or ""))
        topic = html.escape(str(card.get("topic") or f"Card {idx}"))
        items_html.append(
            f'<div class="flashcard" style="animation-delay:{min(idx - 1, 8) * 50}ms;">'
            f'<div>'
            f'<div class="flashcard-top">'
            f'<span class="flashcard-label">Prompt</span>'
            f'<span class="flashcard-tag">{topic}</span>'
            f'</div>'
            f'<div class="flashcard-front">{front}</div>'
            f'</div>'
            f'<details class="flashcard-flip">'
            f'<summary>Reveal answer</summary>'
            f'<div class="flashcard-back">{back}</div>'
            f'</details>'
            f'</div>'
        )
    st.markdown(f'<div class="flashcard-grid">{"".join(items_html)}</div>', unsafe_allow_html=True)


def render_quiz_question_card(q_index: int, total: int, question: str, topic: str = "") -> None:
    """Render a styled quiz question header card."""
    meta = f"Question {q_index} of {total}" + (f" · {html.escape(topic)}" if topic else "")
    st.markdown(
        f'<div class="quiz-q-card">'
        f'<div class="quiz-q-meta">{meta}</div>'
        f'<div class="quiz-q-text">{html.escape(question)}</div>'
        f'</div>',
        unsafe_allow_html=True,
    )


def render_quiz_result_card(is_correct: bool, question: str, user_answer: str, correct_answer: str, explanation: str = "") -> None:
    """Render semantic right/wrong result feedback card."""
    css_class = "quiz-result-correct" if is_correct else "quiz-result-wrong"
    badge = "Correct" if is_correct else "Needs review"
    exp_html = f'<div style="margin-top:0.35rem;opacity:0.92;">{html.escape(explanation)}</div>' if explanation else ""
    st.markdown(
        f'<div class="{css_class}">'
        f'<strong>{badge}</strong> — {html.escape(question)}<br/>'
        f'<span>Your answer: {html.escape(user_answer)}</span>'
        + (f' · <span>Correct: {html.escape(correct_answer)}</span>' if not is_correct else "")
        + exp_html
        + '</div>',
        unsafe_allow_html=True,
    )


def render_metric_card(label: str, value: str, sub: str = "") -> None:
    """Render a clean KPI card inside the warm cream system."""
    sub_html = f'<div class="metric-sub">{html.escape(sub)}</div>' if sub else ""
    st.markdown(
        f'<div class="sm-card" style="padding:1rem 1.15rem;">'
        f'<div class="metric-label">{html.escape(label)}</div>'
        f'<div class="metric-value">{html.escape(value)}</div>'
        f'{sub_html}'
        f'</div>',
        unsafe_allow_html=True,
    )


def render_score_history_chart(scores: list[dict]) -> None:
    """Render an animated pill bar chart of recent quiz scores (0–100)."""
    if not scores:
        st.markdown('<div class="chat-empty-state">Complete a quiz to see your score trend.</div>', unsafe_allow_html=True)
        return

    cols = []
    for idx, item in enumerate(reversed(scores[-8:]), start=1):
        pct = max(0, min(100, float(item.get("percentage", item.get("score", 0)))))
        label = html.escape(str(item.get("label") or f"#{idx}"))
        cols.append(
            f'<div class="score-bar-col">'
            f'<div class="score-bar-val">{pct:.0f}%</div>'
            f'<div class="score-bar-track"><div class="score-bar-fill" style="height:{pct}%;"></div></div>'
            f'<div class="score-bar-lbl">{label}</div>'
            f'</div>'
        )
    st.markdown(
        f'<div class="sm-card">'
        f'<div class="metric-label" style="margin-bottom:0.2rem;">Score history</div>'
        f'<div class="score-chart">{"".join(cols)}</div>'
        f'</div>',
        unsafe_allow_html=True,
    )


def render_weak_topics_card(topics: list[dict]) -> None:
    """Render accuracy bars for topics needing attention."""
    if not topics:
        st.markdown('<div class="chat-empty-state">No weak topics tracked yet.</div>', unsafe_allow_html=True)
        return

    max_freq = max((int(t.get("frequency", 1)) for t in topics), default=1) or 1
    rows = []
    for t in topics[:6]:
        name = html.escape(str(t.get("topic", "General")))
        if "accuracy" in t:
            pct = max(0, min(100, float(t["accuracy"])))
            badge = f"{pct:.0f}% mastery"
        else:
            freq = int(t.get("frequency", 1))
            pct = max(12, min(100, round((freq / max_freq) * 100)))
            badge = f"{freq} missed"
        rows.append(
            f'<div class="weak-row">'
            f'<div class="weak-head"><span>{name}</span><span class="weak-pct">{badge}</span></div>'
            f'<div class="weak-bar-track"><div class="weak-bar-fill" style="width:{pct}%;"></div></div>'
            f'</div>'
        )
    st.markdown(
        f'<div class="sm-card">'
        f'<div class="metric-label" style="margin-bottom:0.75rem;">Focus topics</div>'
        f'{"".join(rows)}'
        f'</div>',
        unsafe_allow_html=True,
    )


def render_recent_attempts_card(attempts: list[dict]) -> None:
    """Render recent quiz attempt history."""
    if not attempts:
        st.markdown('<div class="chat-empty-state">No attempts recorded yet.</div>', unsafe_allow_html=True)
        return

    rows = []
    for att in attempts[:6]:
        title = html.escape(str(att.get("filename") or att.get("title") or "Quiz Session"))
        meta = html.escape(str(att.get("created_at") or att.get("date") or "Just now"))
        if "total" in att:
            score_label = f"{att['score']}/{att['total']} ({att.get('percentage', 0)}%)"
        else:
            score_label = html.escape(str(att.get("score", "0/0")))
        rows.append(
            f'<div class="attempt-row">'
            f'<div><div class="attempt-title">{title}</div><div class="attempt-meta">{meta}</div></div>'
            f'<span class="attempt-score-pill">{score_label}</span>'
            f'</div>'
        )
    st.markdown(
        f'<div class="sm-card">'
        f'<div class="metric-label" style="margin-bottom:0.35rem;">Recent attempts</div>'
        f'{"".join(rows)}'
        f'</div>',
        unsafe_allow_html=True,
    )
