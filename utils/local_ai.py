import math
import re
from collections import Counter
import numpy as np

STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "by", "for", "from", "has", "he",
    "in", "is", "it", "its", "of", "on", "that", "the", "to", "was", "were",
    "will", "with", "this", "these", "those", "or", "not", "can", "but", "if",
    "into", "about", "what", "which", "who", "how", "when", "where", "why",
    "your", "you", "we", "they", "their", "our", "all", "also", "have", "had",
    "explain", "tell", "give", "me", "please", "define", "describe", "pdf",
}

SUMMARY_INTENT_WORDS = {"summary", "summarize", "summarise", "overview", "gist", "tldr", "about"}
KEYPOINTS_INTENT_WORDS = {"formula", "formulas", "keypoints", "points", "tricks", "shortcuts", "rules"}
FLASHCARD_INTENT_WORDS = {"flashcard", "flashcards", "cards"}
QUIZ_INTENT_WORDS = {"quiz", "mcq", "mcqs", "test", "questions"}


def _tokenize(text: str) -> list[str]:
    tokens = re.findall(r"[a-zA-Z0-9_]{2,}", text.lower())
    return [t for t in tokens if t not in STOPWORDS]


def _normalize_line(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", text.lower()).strip()


def _jaccard(a: set[str], b: set[str]) -> float:
    if not a or not b:
        return 0.0
    return len(a & b) / len(a | b)


def _extract_clean_units(pages: list[dict]) -> tuple[list[dict], list[dict]]:
    """
    Extract clean, deduplicated sentences/lines and headings while removing
    repeated running headers/footers across pages.
    """
    raw_lines_by_page: list[tuple[int, list[str]]] = []
    line_page_freq: Counter[str] = Counter()

    for p in pages:
        page_num = p["page"]
        raw = p["text"].strip()
        if not raw:
            continue
        lines = [re.sub(r"\s+", " ", ln).strip(" -•*\t") for ln in raw.splitlines()]
        lines = [ln for ln in lines if len(ln) >= 6]
        raw_lines_by_page.append((page_num, lines))
        for norm in {_normalize_line(ln) for ln in lines if ln}:
            if norm:
                line_page_freq[norm] += 1

    num_pages = max(1, len(raw_lines_by_page))
    repeated_threshold = 2 if num_pages >= 3 else 999

    units: list[dict] = []
    headings: list[dict] = []
    seen_units: list[set[str]] = []

    for page_num, lines in raw_lines_by_page:
        filtered = [
            ln for ln in lines
            if line_page_freq[_normalize_line(ln)] < repeated_threshold
            and not re.fullmatch(r"(page\s*)?\d+(\s*/\s*\d+)?", ln.lower())
        ]

        # Detect short section headings
        for idx, ln in enumerate(filtered):
            if (
                10 <= len(ln) <= 95
                and not ln.endswith(".")
                and (re.match(r"^(\d+[\.\)]|[A-Z][A-Za-z0-9\s,&/\-()]+:)", ln) or ln.istitle())
            ):
                next_ctx = filtered[idx + 1] if idx + 1 < len(filtered) else ""
                headings.append({"page": page_num, "title": ln, "context": next_ctx})

        # Merge short broken lines into coherent sentences/chunks
        merged_blocks: list[str] = []
        buf = ""
        for ln in filtered:
            if not buf:
                buf = ln
            elif buf.endswith((".", "!", "?", ";")) or len(buf) > 160:
                merged_blocks.append(buf)
                buf = ln
            else:
                buf = f"{buf} {ln}"
        if buf:
            merged_blocks.append(buf)

        for block in merged_blocks:
            for sent in re.split(r"(?<=[.!?])\s+", block):
                cleaned = re.sub(r"\s+", " ", sent).strip()
                toks = _tokenize(cleaned)
                if len(cleaned) < 26 or len(toks) < 4:
                    continue
                tok_set = set(toks)
                if any(_jaccard(tok_set, prev) > 0.78 for prev in seen_units):
                    continue
                seen_units.append(tok_set)
                units.append({"page": page_num, "text": cleaned, "tokens": toks})

    return units, headings


def _build_tfidf_matrix(docs: list[list[str]]) -> tuple[np.ndarray, dict[str, int], np.ndarray]:
    """Build an L2-normalized TF-IDF matrix using NumPy."""
    n_docs = len(docs)
    df: Counter[str] = Counter()
    for tokens in docs:
        df.update(set(tokens))

    vocab = {term: idx for idx, term in enumerate(df.keys())}
    n_terms = len(vocab)
    if n_docs == 0 or n_terms == 0:
        return np.zeros((0, 0)), vocab, np.zeros(0)

    idf = np.array(
        [math.log((n_docs + 1) / (df[term] + 1)) + 1.0 for term in vocab],
        dtype=np.float32,
    )
    mat = np.zeros((n_docs, n_terms), dtype=np.float32)

    for row_idx, tokens in enumerate(docs):
        counts = Counter(tokens)
        total = max(1, len(tokens))
        for term, cnt in counts.items():
            col_idx = vocab[term]
            mat[row_idx, col_idx] = (cnt / total) * idf[col_idx]

    norms = np.linalg.norm(mat, axis=1, keepdims=True)
    norms[norms == 0] = 1.0
    mat = mat / norms
    return mat, vocab, idf


def _rank_central_units(units: list[dict], top_k: int = 8) -> list[dict]:
    """Rank unique content units by centrality across the document."""
    if not units:
        return []
    doc_tokens = [u["tokens"] for u in units]
    mat, _, _ = _build_tfidf_matrix(doc_tokens)
    if mat.size == 0:
        return units[:top_k]

    centroid = mat.mean(axis=0)
    c_norm = np.linalg.norm(centroid)
    if c_norm > 0:
        centroid = centroid / c_norm

    scores = mat @ centroid
    # Slight boost for explanatory / definition sentences
    for i, u in enumerate(units):
        low = u["text"].lower()
        if any(marker in low for marker in (" is ", " means ", "=", "→", "⇒", ":")):
            scores[i] *= 1.15

    ranked = np.argsort(scores)[::-1]
    chosen_indices: list[int] = []
    page_counts: Counter[int] = Counter()

    # Ensure diversity across pages
    for idx in ranked:
        page_num = units[int(idx)]["page"]
        if page_counts[page_num] >= 2 and len(units) > top_k:
            continue
        chosen_indices.append(int(idx))
        page_counts[page_num] += 1
        if len(chosen_indices) >= top_k:
            break

    chosen_indices.sort()
    return [units[i] for i in chosen_indices]


def local_answer_question(pages: list[dict], question: str, top_k: int = 5) -> str:
    """Think through user intent and answer offline using TF-IDF + definition/phrase scoring."""
    raw_q_words = set(re.findall(r"[a-zA-Z]+", question.lower()))
    if raw_q_words & SUMMARY_INTENT_WORDS and len(raw_q_words) <= 8:
        return local_run_study_tool(pages, "Summarize PDF")
    if raw_q_words & KEYPOINTS_INTENT_WORDS and len(raw_q_words) <= 8:
        return local_run_study_tool(pages, "Key Points & Formulas")
    if raw_q_words & FLASHCARD_INTENT_WORDS and len(raw_q_words) <= 8:
        return local_run_study_tool(pages, "Flashcards")
    if raw_q_words & QUIZ_INTENT_WORDS and len(raw_q_words) <= 8:
        return local_run_study_tool(pages, "Quiz MCQs")

    units, _ = _extract_clean_units(pages)
    if not units:
        return "⚠️ No extractable text was found in this PDF to answer from."

    query_tokens = _tokenize(question)
    if not query_tokens:
        return "Please enter a more specific question with keywords from the document."

    doc_tokens = [u["tokens"] for u in units]
    mat, vocab, idf = _build_tfidf_matrix(doc_tokens)
    if mat.size == 0:
        return "Could not index document terms."

    q_vec = np.zeros(len(vocab), dtype=np.float32)
    q_counts = Counter(query_tokens)
    for term, cnt in q_counts.items():
        if term in vocab:
            idx = vocab[term]
            q_vec[idx] = (cnt / len(query_tokens)) * idf[idx]

    q_norm = np.linalg.norm(q_vec)
    if q_norm == 0:
        return (
            "🤖 **Local AI (Offline):** I couldn't find those exact terms in the PDF. "
            "Try asking about a specific topic, formula, or ask for a **summary**."
        )
    q_vec = q_vec / q_norm

    scores = mat @ q_vec
    query_phrase = " ".join(query_tokens)

    # Boost exact phrase matches and definition-style answers
    for i, u in enumerate(units):
        low = u["text"].lower()
        if len(query_tokens) >= 2 and query_phrase in low:
            scores[i] += 0.35
        if any(m in low for m in (" is ", " are ", " means ", " defined ", "=", "→", "⇒", ":")):
            scores[i] += 0.08

    ranked_indices = np.argsort(scores)[::-1]
    selected: list[dict] = []
    for idx in ranked_indices:
        if scores[idx] <= 0.06:
            break
        selected.append(units[int(idx)])
        if len(selected) >= top_k:
            break

    if not selected:
        return "🤖 **Local AI (Offline):** No closely matching passages were found for that question."

    best = selected[0]
    lines = [
        f"🤖 **Direct Answer:** {best['text']} **[Page {best['page']}]**\n",
    ]
    if len(selected) > 1:
        lines.append("**Supporting Details from PDF:**")
        for item in selected[1:]:
            lines.append(f"- {item['text']} **[Page {item['page']}]**")
    return "\n".join(lines)


def local_run_study_tool(pages: list[dict], tool_name: str) -> str:
    """Run Summarize, Key Points, Flashcards, or Quiz MCQs completely offline."""
    units, headings = _extract_clean_units(pages)
    if not units:
        return "⚠️ No extractable text was found in this PDF."

    if tool_name == "Summarize PDF":
        top = _rank_central_units(units, top_k=min(10, max(5, len(pages) + 2)))
        lines = ["### 📋 Document Overview"]
        if headings:
            unique_topics: list[str] = []
            seen_h: set[str] = set()
            for h in headings:
                norm = _normalize_line(h["title"])
                if norm not in seen_h:
                    seen_h.add(norm)
                    unique_topics.append(f"{h['title']} *(Page {h['page']})*")
                if len(unique_topics) >= 6:
                    break
            lines.append("**Main Topics Covered:** " + " • ".join(unique_topics) + "\n")

        lines.append("### ✨ Key Takeaways")
        for u in top:
            lines.append(f"- {u['text']} **[Page {u['page']}]**")
        return "\n".join(lines)

    if tool_name == "Key Points & Formulas":
        formula_hits = [
            u for u in units
            if any(sym in u["text"] for sym in ("=", "→", "⇒", "O(", "≤", "≥", "∈", "∪", "∩"))
            or any(
                kw in u["text"].lower()
                for kw in ("formula", "theorem", "rule", "trick", "complexity", "lemma", "bound", "always")
            )
        ]
        chosen = formula_hits[:12] if len(formula_hits) >= 4 else _rank_central_units(units, top_k=10)
        lines = ["### 🎯 Key Points, Rules & Formulas\n"]
        for u in chosen:
            lines.append(f"- {u['text']} **[Page {u['page']}]**")
        return "\n".join(lines)

    if tool_name == "Flashcards":
        colon_cards = [
            u for u in units
            if ":" in u["text"] and 4 <= len(u["text"].split(":", 1)[0].strip()) <= 65
        ]
        source_pool = colon_cards[:6] + [
            u for u in _rank_central_units(units, top_k=10) if u not in colon_cards[:6]
        ]

        lines = ["### 🗂 Study Flashcards\n"]
        for idx, u in enumerate(source_pool[:8], start=1):
            text = u["text"]
            if ":" in text:
                head, tail = text.split(":", 1)
                if 4 <= len(head.strip()) <= 65 and len(tail.strip()) >= 12:
                    lines.append(
                        f"**Card {idx} — Q:** What does **{head.strip()}** state or mean?\n"
                        f"**A:** {tail.strip()} **[Page {u['page']}]**\n"
                    )
                    continue
            topic_words = [w.title() for w in u["tokens"][:3]]
            topic = " ".join(topic_words) if topic_words else f"Concept {idx}"
            lines.append(
                f"**Card {idx} — Q:** Explain **{topic}** based on the notes.\n"
                f"**A:** {text} **[Page {u['page']}]**\n"
            )
        return "\n".join(lines)

    if tool_name == "Quiz MCQs":
        top = _rank_central_units(units, top_k=7)
        # Prefer informative domain terms (length >= 5) for clean fill-in-the-blank MCQs
        term_counts = Counter(
            t for u in units for t in u["tokens"] if len(t) >= 5 and not t.isdigit()
        )
        all_terms = [term for term, _ in term_counts.most_common(50)]

        lines = ["### ❓ Practice Quiz (MCQs)\n"]
        answers: list[str] = []
        letters = ["A", "B", "C", "D"]
        q_num = 0

        for u in top:
            candidates = [t for t in u["tokens"] if len(t) >= 5 and not t.isdigit()]
            if not candidates:
                continue
            target = max(candidates, key=lambda t: (term_counts[t] <= 12, len(t)))
            blanked = re.sub(rf"\b{re.escape(target)}\b", "______", u["text"], count=1, flags=re.IGNORECASE)
            if blanked == u["text"]:
                continue

            q_num += 1
            distractors = [t for t in all_terms if t != target]
            start_i = (q_num * 3) % max(1, len(distractors) - 3)
            picked = distractors[start_i : start_i + 3]
            while len(picked) < 3:
                picked.append(f"concept_{len(picked) + 1}")

            pool = [target] + picked
            shift = q_num % 4
            options = pool[-shift:] + pool[:-shift]
            correct_letter = letters[options.index(target)]

            lines.append(f"**Q{q_num}.** Fill in the blank: {blanked} **[Page {u['page']}]**")
            for opt_letter, opt_val in zip(letters, options):
                lines.append(f"- **{opt_letter})** {opt_val}")
            lines.append("")
            answers.append(f"- **Q{q_num}:** **{correct_letter}) {target}** — *{u['text']}* **[Page {u['page']}]**")
            if q_num >= 5:
                break

        if not answers:
            return "⚠️ Not enough distinct text to generate quiz questions from this PDF."

        lines.append("---\n### ✅ Answer Key")
        lines.extend(answers)
        return "\n".join(lines)

    raise ValueError(f"Unknown study tool: {tool_name}")
