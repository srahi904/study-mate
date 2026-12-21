import streamlit as st

from ui import (
    format_file_size,
    inject_custom_styles,
    render_ai_result_bubble,
    render_hero,
    render_page_bubble,
    render_page_jump_pills,
    render_status_bubble,
)
from utils import (
    ask_pdf_question,
    export_as_json,
    export_as_markdown,
    export_as_txt,
    extract_text_from_pdf,
    get_pdf_page_count,
    run_study_tool,
)

st.set_page_config(
    page_title="AI PDF Reader",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="collapsed",
)

inject_custom_styles()
render_hero()

uploaded_files = st.file_uploader(
    "Upload your PDF(s)",
    type=["pdf"],
    accept_multiple_files=True,
)

if uploaded_files:
    file_map = {f"{f.name} ({format_file_size(f.size)})": f for f in uploaded_files}
    selected_label = (
        list(file_map.keys())[0]
        if len(file_map) == 1
        else st.selectbox("Active PDF document", list(file_map.keys()))
    )
    active_file = file_map[selected_label]
    total_pdf_pages = get_pdf_page_count(active_file)
    file_token = f"{active_file.name}:{active_file.size}"

    col_mode, col_start, col_end, col_btn = st.columns(
        [2.2, 1, 1, 1.4], vertical_alignment="bottom"
    )
    with col_mode:
        extract_mode = st.selectbox(
            "Extraction format",
            ["Plain Text", "Formatted Markdown (pymupdf4llm)"],
        )
    with col_start:
        start_page = int(
            st.number_input(
                "From page",
                min_value=1,
                max_value=total_pdf_pages,
                value=1,
                step=1,
            )
        )
    with col_end:
        end_page = int(
            st.number_input(
                "To page",
                min_value=1,
                max_value=total_pdf_pages,
                value=total_pdf_pages,
                step=1,
            )
        )

    mode_key = "markdown" if extract_mode.startswith("Formatted") else "text"

    with col_btn:
        extract_clicked = st.button(
            "✨ Extract Text", type="primary", use_container_width=True
        )

    if extract_clicked:
        with st.spinner("Extracting pages..."):
            extracted = extract_text_from_pdf(
                active_file,
                mode=mode_key,
                start_page=start_page,
                end_page=end_page,
            )
            st.session_state.setdefault("docs", {})[file_token] = extracted
            st.session_state.setdefault("chats", {}).setdefault(file_token, [])
            st.session_state.setdefault("study_results", {}).pop(file_token, None)

    extracted_data = st.session_state.get("docs", {}).get(file_token)

    if not extracted_data:
        render_status_bubble(
            f"✓ Loaded: {active_file.name}",
            [
                f"📦 {format_file_size(active_file.size)}",
                f"📑 {total_pdf_pages} total pages",
            ],
        )
    else:
        total_extracted = len(extracted_data)
        total_chars = sum(len(p["text"]) for p in extracted_data)
        base_name = active_file.name.rsplit(".", 1)[0]

        render_status_bubble(
            f"✓ {active_file.name} — Ready",
            [
                f"📦 {format_file_size(active_file.size)}",
                f"📑 {total_extracted}/{total_pdf_pages} pages",
                f"🔤 {total_chars:,} chars",
            ],
        )

        tab_reader, tab_chat, tab_study = st.tabs(
            ["📄 Document Reader", "💬 AI Chat Q&A", "🧠 AI Study Tools"]
        )

        with tab_reader:
            search_query = st.text_input(
                "Filter pages by keyword",
                placeholder="Type a keyword to filter & highlight...",
                label_visibility="collapsed",
            ).strip()

            col_txt, col_md, col_json = st.columns(3)
            with col_txt:
                st.download_button(
                    "⬇ Export .txt",
                    data=export_as_txt(extracted_data),
                    file_name=f"{base_name}_extracted.txt",
                    mime="text/plain",
                )
            with col_md:
                st.download_button(
                    "⬇ Export .md",
                    data=export_as_markdown(extracted_data, title=base_name),
                    file_name=f"{base_name}_extracted.md",
                    mime="text/markdown",
                )
            with col_json:
                st.download_button(
                    "⬇ Export .json",
                    data=export_as_json(extracted_data, active_file.name),
                    file_name=f"{base_name}_extracted.json",
                    mime="application/json",
                )

            filtered_pages = [
                p
                for p in extracted_data
                if not search_query or search_query.lower() in p["text"].lower()
            ]

            render_page_jump_pills(filtered_pages)

            if not filtered_pages:
                st.info("No pages matched your filter keyword.")
            else:
                st.markdown(
                    f'<div class="results-summary"><span>Showing {len(filtered_pages)} of {total_extracted} extracted pages</span></div>',
                    unsafe_allow_html=True,
                )
                for page_data in filtered_pages:
                    render_page_bubble(page_data, search_query)

        with tab_chat:
            col_engine, col_clear = st.columns([3, 1], vertical_alignment="center")
            with col_engine:
                st.caption("🤖 AI Engine: **Built-in Local AI (Offline)**")

            chat_pairs = st.session_state.setdefault("chat_pairs", {}).setdefault(file_token, [])
            with col_clear:
                if chat_pairs and st.button("🗑 Clear Chat", key="clear_chat_btn", use_container_width=True):
                    st.session_state["chat_pairs"][file_token] = []
                    st.rerun()

            question = st.chat_input("Ask anything about this PDF...")
            if question:
                with st.spinner("Searching PDF with Local AI..."):
                    answer = ask_pdf_question(extracted_data, question)
                chat_pairs.insert(0, {"question": question, "answer": answer})
                st.rerun()

            for pair in chat_pairs:
                with st.chat_message("user"):
                    st.markdown(pair["question"])
                with st.chat_message("assistant"):
                    st.markdown(pair["answer"])

        with tab_study:
            st.caption("🤖 AI Engine: **Built-in Local AI (Offline)**")
            tools = [
                ("📝 Summarize", "Summarize PDF"),
                ("🎯 Key Points", "Key Points & Formulas"),
                ("🗂 Flashcards", "Flashcards"),
                ("❓ Quiz MCQs", "Quiz MCQs"),
            ]
            cols = st.columns(len(tools))
            for col, (btn_label, tool_name) in zip(cols, tools):
                with col:
                    if st.button(btn_label, key=f"tool_{tool_name}"):
                        with st.spinner(f"Generating {tool_name}..."):
                            result = run_study_tool(extracted_data, tool_name)
                            st.session_state.setdefault("study_results", {})[file_token] = (
                                tool_name,
                                result,
                            )

            saved_study = st.session_state.get("study_results", {}).get(file_token)
            if saved_study:
                render_ai_result_bubble(saved_study[0], saved_study[1])
