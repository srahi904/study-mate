import streamlit as st


def inject_custom_styles() -> None:
    """Inject a warm aesthetic cream + tactile jelly-glass AI StudyMate design system."""
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@600;700&display=swap');

        :root {
            color-scheme: light;
            --bg: #FAFAF8;
            --cream-soft: #F5F2EB;
            --cream-pill: #EFECE4;
            --surface: #FFFFFF;
            --glass: rgba(255, 255, 255, 0.82);
            --border: #E7E5E0;
            --border-strong: #D6D2C7;
            --text: #1C1C1A;
            --muted: #6F6E69;
            --primary: #1C1C1A;
            --primary-hover: #2E2E2A;
            --correct-bg: #F0FDF4;
            --correct-border: #86EFAC;
            --correct-text: #166534;
            --wrong-bg: #FEF2F2;
            --wrong-border: #FCA5A5;
            --wrong-text: #991B1B;
            --shadow-soft: 0 2px 10px rgba(28, 28, 26, 0.035), 0 1px 2px rgba(28, 28, 26, 0.02);
            --shadow-float: 0 14px 32px rgba(28, 28, 26, 0.075), 0 3px 8px rgba(28, 28, 26, 0.03);
            --shadow-jelly: inset 0 1px 0 rgba(255, 255, 255, 0.85), 0 8px 22px rgba(28, 28, 26, 0.14);
            --ease: 200ms cubic-bezier(0.22, 1, 0.36, 1);
            --spring: 420ms cubic-bezier(0.34, 1.56, 0.64, 1);
        }

        html, body, [class*="css"] {
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
            color: var(--text);
            -webkit-font-smoothing: antialiased;
            scroll-behavior: smooth;
        }

        .stApp {
            background:
                radial-gradient(900px 420px at 12% -6%, rgba(239, 232, 214, 0.72), transparent 65%),
                radial-gradient(760px 380px at 92% 4%, rgba(245, 240, 228, 0.65), transparent 60%),
                var(--bg);
            color: var(--text);
        }

        #MainMenu, footer, [data-testid="stAppDeployButton"], [data-testid="stHeaderActionElements"] {
            visibility: hidden;
            display: none !important;
        }

        header[data-testid="stHeader"] {
            background: transparent;
            height: 0.5rem !important;
            min-height: 0.5rem !important;
        }

        /* Main container */
        [data-testid="stMainBlockContainer"],
        [data-testid="stAppViewBlockContainer"],
        .block-container {
            max-width: 900px !important;
            width: 100% !important;
            margin-left: auto !important;
            margin-right: auto !important;
            padding: 0.65rem 1.75rem 3rem 1.75rem !important;
        }

        /* Sidebar glass-cream */
        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, rgba(255, 255, 255, 0.94) 0%, rgba(247, 244, 238, 0.95) 100%) !important;
            backdrop-filter: blur(14px);
            border-right: 1px solid var(--border) !important;
        }

        [data-testid="stSidebarHeader"] {
            height: 3.1rem !important;
            min-height: 3.1rem !important;
            padding: 0.75rem 0.9rem 0.25rem 1rem !important;
            display: flex !important;
            align-items: center !important;
            justify-content: flex-end !important;
            position: relative !important;
            z-index: 3 !important;
            pointer-events: none !important;
        }

        [data-testid="stSidebarHeader"] button {
            pointer-events: auto !important;
        }

        [data-testid="stSidebarContent"],
        [data-testid="stSidebar"] > div:first-child,
        [data-testid="stSidebarUserContent"] {
            padding-top: 0 !important;
        }

        .sm-wordmark {
            display: flex;
            align-items: center;
            gap: 0.55rem;
            margin-top: -2.85rem;
            margin-bottom: 1.05rem;
            padding: 0.25rem 2.4rem 0.25rem 0.1rem;
            position: relative;
            z-index: 1;
        }

        .sm-wordmark-badge {
            width: 32px;
            height: 32px;
            border-radius: 999px;
            background: linear-gradient(145deg, #2B2B28 0%, #141413 100%);
            color: #FAF8F3;
            display: inline-flex;
            align-items: center;
            justify-content: center;
            font-family: 'Plus Jakarta Sans', 'Inter', sans-serif;
            font-size: 0.88rem;
            font-weight: 700;
            box-shadow: var(--shadow-jelly);
        }

        .sm-wordmark-text {
            font-family: 'Plus Jakarta Sans', 'Inter', sans-serif;
            font-size: 1.02rem;
            font-weight: 700;
            letter-spacing: -0.025em;
            color: var(--text);
        }

        .sm-wordmark-tag {
            margin-left: auto;
            font-size: 0.66rem;
            font-weight: 600;
            color: var(--muted);
            background: var(--cream-pill);
            border: 1px solid var(--border);
            border-radius: 999px;
            padding: 0.14rem 0.52rem;
        }

        /* File uploader */
        [data-testid="stFileUploader"] {
            margin-bottom: 0.65rem;
        }

        [data-testid="stFileUploaderDropzone"] {
            border-radius: 20px !important;
            border: 1.5px dashed var(--border-strong) !important;
            background: rgba(255, 255, 255, 0.72) !important;
            padding: 1.05rem 0.8rem !important;
            display: flex !important;
            flex-direction: column !important;
            align-items: center !important;
            justify-content: center !important;
            text-align: center !important;
            gap: 0.5rem !important;
            transition: transform var(--spring), border-color var(--ease), background-color var(--ease);
        }

        [data-testid="stFileUploaderDropzone"]:hover {
            border-color: var(--primary) !important;
            background: var(--cream-soft) !important;
            transform: translateY(-1px);
        }

        [data-testid="stFileUploaderDropzone"] button {
            border-radius: 999px !important;
            background: var(--surface) !important;
            color: var(--text) !important;
            border: 1px solid var(--border) !important;
            font-size: 0.75rem !important;
            font-weight: 600 !important;
            padding: 0.36rem 0.95rem !important;
            margin: 0 auto !important;
        }

        /* Jelly Buttons */
        div.stButton button,
        div.stDownloadButton button,
        [data-testid="stFormSubmitButton"] button,
        [data-testid="stPopover"] button {
            border-radius: 999px !important;
            font-size: 0.8125rem !important;
            font-weight: 600 !important;
            letter-spacing: -0.01em !important;
            padding: 0.5rem 1.15rem !important;
            transition: transform var(--spring), background-color var(--ease), border-color var(--ease), box-shadow var(--ease) !important;
        }

        div.stButton button[kind="primary"],
        [data-testid="stFormSubmitButton"] button {
            background: linear-gradient(180deg, #2A2A27 0%, #161614 100%) !important;
            color: #FAF8F3 !important;
            border: 1px solid var(--primary) !important;
            box-shadow: var(--shadow-jelly) !important;
        }

        div.stButton button[kind="primary"]:hover,
        [data-testid="stFormSubmitButton"] button:hover {
            transform: translateY(-2px) scale(1.02);
            box-shadow: 0 12px 26px rgba(28, 28, 26, 0.2) !important;
        }

        div.stButton button:active,
        div.stDownloadButton button:active,
        [data-testid="stFormSubmitButton"] button:active,
        [data-testid="stPopover"] button:active {
            transform: scale(0.94) !important;
        }

        div.stButton button[kind="secondary"],
        div.stDownloadButton button,
        [data-testid="stPopover"] button {
            background: var(--glass) !important;
            backdrop-filter: blur(8px);
            color: var(--text) !important;
            border: 1px solid var(--border) !important;
            box-shadow: var(--shadow-soft) !important;
        }

        div.stButton button[kind="secondary"]:hover,
        div.stDownloadButton button:hover,
        [data-testid="stPopover"] button:hover {
            background: var(--cream-soft) !important;
            border-color: var(--border-strong) !important;
            transform: translateY(-1.5px);
            box-shadow: var(--shadow-float) !important;
        }

        /* Cards & Containers */
        .sm-card,
        [data-testid="stVerticalBlockBorderWrapper"] {
            background: var(--glass) !important;
            backdrop-filter: blur(10px);
            border: 1px solid var(--border) !important;
            border-radius: 20px !important;
            box-shadow: var(--shadow-soft) !important;
            transition: border-color var(--ease), transform var(--spring), box-shadow var(--ease);
        }

        .sm-card {
            padding: 1.25rem 1.4rem;
            margin-bottom: 0.9rem;
        }

        .sm-card:hover {
            border-color: var(--border-strong) !important;
            box-shadow: var(--shadow-float) !important;
            transform: translateY(-2px);
        }

        .sm-file-card {
            background: var(--surface);
            border: 1px solid var(--border);
            border-radius: 18px;
            box-shadow: var(--shadow-soft);
            padding: 0.85rem 1rem;
            margin: 0.65rem 0 0.9rem 0;
        }

        .sm-file-top {
            display: flex;
            align-items: center;
            gap: 0.5rem;
        }

        .sm-file-dot {
            width: 8px;
            height: 8px;
            border-radius: 999px;
            background: var(--primary);
            flex-shrink: 0;
        }

        .sm-file-name {
            font-size: 0.8rem;
            font-weight: 600;
            color: var(--text);
            white-space: nowrap;
            overflow: hidden;
            text-overflow: ellipsis;
        }

        .sm-file-meta {
            font-size: 0.72rem;
            color: var(--muted);
            margin-top: 0.25rem;
            padding-left: 0.85rem;
        }

        /* Slim Glass Header */
        .sm-header {
            position: sticky;
            top: 0.35rem;
            z-index: 20;
            display: flex;
            flex-wrap: wrap;
            align-items: center;
            justify-content: space-between;
            gap: 0.75rem;
            padding: 0.68rem 1rem;
            margin-bottom: 0.65rem;
            border-radius: 999px;
            background: var(--glass);
            backdrop-filter: blur(14px);
            border: 1px solid var(--border);
            box-shadow: var(--shadow-soft);
        }

        .sm-breadcrumb {
            display: flex;
            flex-wrap: wrap;
            align-items: center;
            gap: 0.45rem;
            min-width: 0;
        }

        .sm-breadcrumb-label {
            font-size: 0.76rem;
            font-weight: 500;
            color: var(--muted);
        }

        .sm-breadcrumb-sep {
            color: var(--border-strong);
        }

        .sm-breadcrumb-file {
            font-size: 0.88rem;
            font-weight: 600;
            color: var(--text);
            max-width: 340px;
            white-space: nowrap;
            overflow: hidden;
            text-overflow: ellipsis;
        }

        .sm-status-pill {
            display: inline-flex;
            align-items: center;
            gap: 0.38rem;
            padding: 0.24rem 0.75rem;
            border-radius: 999px;
            font-size: 0.74rem;
            font-weight: 600;
            color: var(--text);
            background: var(--cream-soft);
            border: 1px solid var(--border);
        }

        .sm-status-dot {
            width: 6px;
            height: 6px;
            border-radius: 999px;
            background: var(--primary);
        }

        /* Segmented Jelly Pill Navigation (Main area only, never Sidebar or Forms) */
        [data-testid="stMain"] [data-testid="stRadio"]:not([data-testid="stForm"] [data-testid="stRadio"]) div[role="radiogroup"] {
            display: inline-flex !important;
            flex-wrap: wrap !important;
            gap: 3px !important;
            padding: 4px !important;
            background: var(--cream-pill) !important;
            border: 1px solid var(--border) !important;
            border-radius: 999px !important;
            width: fit-content !important;
            max-width: 100% !important;
            box-shadow: inset 0 1px 3px rgba(28, 28, 26, 0.05) !important;
        }

        [data-testid="stMain"] [data-testid="stRadio"]:not([data-testid="stForm"] [data-testid="stRadio"]) label > div:not(:has([data-testid="stMarkdownContainer"])),
        [data-testid="stMain"] [data-testid="stRadio"]:not([data-testid="stForm"] [data-testid="stRadio"]) input[type="radio"],
        [data-testid="stMain"] [data-testid="stRadio"]:not([data-testid="stForm"] [data-testid="stRadio"]) svg {
            display: none !important;
            width: 0 !important;
            height: 0 !important;
            margin: 0 !important;
            padding: 0 !important;
        }

        [data-testid="stMain"] [data-testid="stRadio"]:not([data-testid="stForm"] [data-testid="stRadio"]) label {
            padding: 7px 18px !important;
            border-radius: 999px !important;
            background: transparent !important;
            border: 1px solid transparent !important;
            font-size: 0.84rem !important;
            font-weight: 500 !important;
            color: var(--muted) !important;
            margin: 0 !important;
            transition: transform var(--spring), background-color var(--ease), color var(--ease), box-shadow var(--ease) !important;
        }

        [data-testid="stMain"] [data-testid="stRadio"]:not([data-testid="stForm"] [data-testid="stRadio"]) label:hover {
            color: var(--text) !important;
            background: rgba(255, 255, 255, 0.72) !important;
            transform: translateY(-1px);
        }

        [data-testid="stMain"] [data-testid="stRadio"]:not([data-testid="stForm"] [data-testid="stRadio"]) label:active {
            transform: scale(0.94) !important;
        }

        [data-testid="stMain"] [data-testid="stRadio"]:not([data-testid="stForm"] [data-testid="stRadio"]) label:has(input:checked) {
            background: linear-gradient(180deg, #2A2A27 0%, #161614 100%) !important;
            color: #FAF8F3 !important;
            box-shadow: 0 4px 14px rgba(28, 28, 26, 0.18) !important;
        }

        [data-testid="stMain"] [data-testid="stRadio"]:not([data-testid="stForm"] [data-testid="stRadio"]) label:has(input:checked) p {
            color: #FAF8F3 !important;
        }

        /* Sidebar vertical radio list (Extraction format) */
        [data-testid="stSidebar"] [data-testid="stRadio"] div[role="radiogroup"] {
            display: flex !important;
            flex-direction: column !important;
            gap: 0.3rem !important;
            padding: 0.15rem 0 !important;
            background: transparent !important;
            border: none !important;
            border-radius: 12px !important;
            width: 100% !important;
            box-shadow: none !important;
        }

        [data-testid="stSidebar"] [data-testid="stRadio"] label {
            display: flex !important;
            align-items: center !important;
            gap: 0.5rem !important;
            width: 100% !important;
            padding: 0.48rem 0.7rem !important;
            border-radius: 12px !important;
            background: transparent !important;
            border: 1px solid transparent !important;
            font-size: 0.8rem !important;
            font-weight: 500 !important;
            color: var(--text) !important;
            box-shadow: none !important;
            transform: none !important;
        }

        [data-testid="stSidebar"] [data-testid="stRadio"] label > div:first-child,
        [data-testid="stSidebar"] [data-testid="stRadio"] input[type="radio"] {
            display: inline-flex !important;
            width: auto !important;
            height: auto !important;
        }

        [data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
            background: rgba(28, 28, 26, 0.04) !important;
            color: var(--text) !important;
            transform: none !important;
        }

        [data-testid="stSidebar"] [data-testid="stRadio"] label:has(input:checked) {
            background: var(--surface) !important;
            border-color: var(--border) !important;
            color: var(--text) !important;
            font-weight: 600 !important;
            box-shadow: var(--shadow-soft) !important;
        }

        [data-testid="stSidebar"] [data-testid="stRadio"] label:has(input:checked) p {
            color: var(--text) !important;
        }

        /* Inputs & Selectboxes */
        [data-testid="InputInstructions"] {
            display: none !important;
        }

        [data-testid="stTextInputRootElement"],
        [data-testid="stTextInput"] div[data-baseweb="input"],
        [data-testid="stSelectbox"] div[data-baseweb="select"] > div {
            border-radius: 999px !important;
            background: var(--surface) !important;
            border: 1px solid var(--border) !important;
            box-shadow: var(--shadow-soft) !important;
        }

        [data-testid="stTextInput"] div[data-baseweb="base-input"] {
            border: none !important;
            background: transparent !important;
        }

        [data-testid="stTextInputRootElement"]:focus-within,
        [data-testid="stTextInput"] div[data-baseweb="input"]:focus-within {
            border-color: var(--primary) !important;
        }

        [data-testid="stTextInput"] input {
            background: transparent !important;
            color: var(--text) !important;
            font-size: 0.84rem !important;
            padding: 0.54rem 1.05rem !important;
        }

        /* Expander */
        [data-testid="stExpander"] {
            border-radius: 16px !important;
            border: 1px solid var(--border) !important;
            background: var(--cream-soft) !important;
            overflow: hidden !important;
            margin-bottom: 0.65rem !important;
        }

        [data-testid="stExpander"] summary {
            font-size: 0.8rem !important;
            font-weight: 600 !important;
            color: var(--text) !important;
            padding: 0.6rem 0.9rem !important;
        }

        /* Page Jump Pills */
        .page-jump-bar {
            display: flex;
            flex-wrap: wrap;
            align-items: center;
            gap: 0.42rem;
            margin: 0.55rem 0 0.95rem 0;
        }

        .page-jump-pill {
            display: inline-block;
            padding: 0.28rem 0.82rem;
            border-radius: 999px;
            font-size: 0.75rem;
            font-weight: 500;
            color: var(--muted) !important;
            background: var(--surface);
            border: 1px solid var(--border);
            text-decoration: none !important;
            transition: transform var(--spring), border-color var(--ease), color var(--ease), background-color var(--ease);
        }

        .page-jump-pill.active,
        .page-jump-pill:hover {
            background: var(--primary);
            color: #FAF8F3 !important;
            border-color: var(--primary);
            transform: translateY(-1.5px);
        }

        .page-card-head {
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 0.75rem;
            margin-bottom: 0.65rem;
        }

        .page-card-title {
            font-size: 0.88rem;
            font-weight: 600;
            color: var(--text);
        }

        .page-card-meta {
            font-size: 0.7rem;
            font-weight: 600;
            color: var(--muted);
            background: var(--cream-soft);
            border: 1px solid var(--border);
            border-radius: 999px;
            padding: 0.16rem 0.68rem;
            white-space: nowrap;
        }

        .page-card-body {
            font-size: 0.875rem;
            line-height: 1.68;
            color: var(--text);
            white-space: pre-wrap;
            word-break: break-word;
            max-height: 280px;
            overflow-y: auto;
        }

        mark.search-hit {
            background: #F3E6B3;
            color: var(--text);
            padding: 0.06rem 0.26rem;
            border-radius: 6px;
            font-weight: 500;
        }

        /* Chat Bubbles */
        .chat-empty-state {
            height: 220px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 0.84rem;
            color: var(--muted);
            text-align: center;
            background: var(--cream-soft);
            border: 1px dashed var(--border-strong);
            border-radius: 20px;
            padding: 1rem;
        }

        .chat-row-user {
            display: flex;
            justify-content: flex-end;
            margin-bottom: 0.8rem;
        }

        .chat-bubble-user {
            background: linear-gradient(180deg, #2A2A27 0%, #161614 100%);
            color: #FAF8F3;
            font-size: 0.875rem;
            line-height: 1.62;
            padding: 0.72rem 1.12rem;
            border-radius: 22px;
            border-bottom-right-radius: 6px;
            max-width: 80%;
            box-shadow: var(--shadow-jelly);
            transition: transform var(--spring), box-shadow var(--ease);
        }

        .chat-bubble-user:hover {
            transform: translateY(-1.5px);
        }

        .chat-row-assistant {
            display: flex;
            justify-content: flex-start;
            margin-bottom: 0.8rem;
        }

        .chat-bubble-assistant {
            background: var(--surface);
            color: var(--text);
            border: 1px solid var(--border);
            font-size: 0.875rem;
            line-height: 1.68;
            padding: 0.9rem 1.18rem;
            border-radius: 22px;
            border-bottom-left-radius: 6px;
            max-width: 84%;
            box-shadow: var(--shadow-soft);
            transition: transform var(--spring), border-color var(--ease), box-shadow var(--ease);
        }

        .chat-bubble-assistant:hover {
            transform: translateY(-2px);
            border-color: var(--border-strong);
            box-shadow: var(--shadow-float);
        }

        /* Tactile Flashcards */
        .flashcard-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(265px, 1fr));
            gap: 0.95rem;
            margin-top: 0.55rem;
        }

        .flashcard {
            background: linear-gradient(180deg, #FFFFFF 0%, #FAF7F0 100%);
            border: 1px solid var(--border);
            border-radius: 20px;
            padding: 1.1rem 1.15rem;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
            box-shadow: var(--shadow-soft);
            transition: transform var(--spring), box-shadow var(--ease), border-color var(--ease);
        }

        .flashcard:hover {
            transform: translateY(-3px);
            border-color: var(--border-strong);
            box-shadow: var(--shadow-float);
        }

        .flashcard-top {
            display: flex;
            align-items: center;
            justify-content: space-between;
            margin-bottom: 0.45rem;
        }

        .flashcard-label {
            font-size: 0.68rem;
            font-weight: 700;
            color: var(--muted);
            text-transform: uppercase;
            letter-spacing: 0.05em;
        }

        .flashcard-tag {
            font-size: 0.66rem;
            font-weight: 600;
            color: var(--text);
            background: var(--cream-pill);
            border: 1px solid var(--border);
            border-radius: 999px;
            padding: 0.12rem 0.55rem;
        }

        .flashcard-front {
            font-size: 0.9rem;
            font-weight: 600;
            color: var(--text);
            margin-bottom: 0.85rem;
            line-height: 1.52;
        }

        .flashcard-flip summary {
            list-style: none;
            cursor: pointer;
            font-size: 0.76rem;
            font-weight: 600;
            color: var(--text);
            background: var(--surface);
            border: 1px solid var(--border);
            border-radius: 999px;
            padding: 0.38rem 0.85rem;
            text-align: center;
            transition: transform var(--spring), background-color var(--ease);
        }

        .flashcard-flip summary:hover {
            background: var(--cream-soft);
            transform: scale(1.02);
        }

        .flashcard-flip summary::-webkit-details-marker {
            display: none;
        }

        .flashcard-back {
            margin-top: 0.7rem;
            padding-top: 0.65rem;
            border-top: 1px dashed var(--border-strong);
            font-size: 0.82rem;
            color: var(--text);
            line-height: 1.58;
        }

        /* Quiz Form & Feedback */
        [data-testid="stForm"] {
            background: var(--glass) !important;
            border: 1px solid var(--border) !important;
            border-radius: 20px !important;
            padding: 1.25rem !important;
            box-shadow: var(--shadow-soft) !important;
        }

        [data-testid="stForm"]:has(input[type="text"]) {
            background: transparent !important;
            border: none !important;
            padding: 0 !important;
            box-shadow: none !important;
        }

        [data-testid="stForm"] [data-testid="stRadio"] > div {
            gap: 0.48rem !important;
        }

        [data-testid="stForm"] [data-testid="stRadio"] label {
            padding: 0.48rem 0.95rem !important;
            border-radius: 14px !important;
            background: var(--surface) !important;
            border: 1px solid var(--border) !important;
            font-size: 0.83rem !important;
            color: var(--text) !important;
            transition: transform var(--spring), background-color var(--ease), border-color var(--ease) !important;
        }

        [data-testid="stForm"] [data-testid="stRadio"] label:hover {
            background: var(--cream-soft) !important;
            border-color: var(--border-strong) !important;
            transform: translateX(2px);
        }

        .quiz-q-card {
            padding: 0.95rem 1.1rem;
            margin: 0.55rem 0 0.45rem 0;
            border-radius: 16px;
            background: var(--cream-soft);
            border: 1px solid var(--border);
        }

        .quiz-q-meta {
            font-size: 0.72rem;
            font-weight: 700;
            color: var(--muted);
            margin-bottom: 0.25rem;
            text-transform: uppercase;
            letter-spacing: 0.04em;
        }

        .quiz-q-text {
            font-size: 0.9rem;
            font-weight: 600;
            color: var(--text);
            line-height: 1.52;
        }

        .quiz-result-correct {
            background: var(--correct-bg);
            border: 1px solid var(--correct-border);
            color: var(--correct-text);
            border-radius: 16px;
            padding: 0.9rem 1.1rem;
            margin-bottom: 0.65rem;
            font-size: 0.83rem;
            line-height: 1.55;
        }

        .quiz-result-wrong {
            background: var(--wrong-bg);
            border: 1px solid var(--wrong-border);
            color: var(--wrong-text);
            border-radius: 16px;
            padding: 0.9rem 1.1rem;
            margin-bottom: 0.65rem;
            font-size: 0.83rem;
            line-height: 1.55;
        }

        /* Metrics, Chart & Weak Topics */
        .metric-label {
            font-size: 0.74rem;
            font-weight: 600;
            color: var(--muted);
            text-transform: uppercase;
            letter-spacing: 0.04em;
        }

        .metric-value {
            font-family: 'Plus Jakarta Sans', 'Inter', sans-serif;
            font-size: 1.65rem;
            font-weight: 700;
            color: var(--text);
            letter-spacing: -0.03em;
            margin: 0.2rem 0;
        }

        .metric-sub {
            font-size: 0.72rem;
            color: var(--muted);
        }

        .score-chart {
            height: 160px;
            display: flex;
            align-items: flex-end;
            gap: 0.75rem;
            padding: 1rem 0.45rem 0.25rem 0.45rem;
        }

        .score-bar-col {
            flex: 1 1 0;
            display: flex;
            flex-direction: column;
            align-items: center;
            height: 100%;
            justify-content: flex-end;
            gap: 0.35rem;
        }

        .score-bar-val {
            font-size: 0.7rem;
            font-weight: 700;
            color: var(--text);
        }

        .score-bar-track {
            width: 100%;
            max-width: 44px;
            height: 104px;
            background: var(--cream-pill);
            border: 1px solid var(--border);
            border-radius: 999px;
            display: flex;
            align-items: flex-end;
            overflow: hidden;
            padding: 2px;
        }

        .score-bar-fill {
            width: 100%;
            background: linear-gradient(180deg, #2E2E2A 0%, #161614 100%);
            border-radius: 999px;
            transform-origin: bottom center;
        }

        .score-bar-lbl {
            font-size: 0.68rem;
            color: var(--muted);
            white-space: nowrap;
        }

        .weak-row {
            margin-bottom: 0.85rem;
        }

        .weak-row:last-child {
            margin-bottom: 0;
        }

        .weak-head {
            display: flex;
            justify-content: space-between;
            align-items: center;
            font-size: 0.82rem;
            font-weight: 600;
            color: var(--text);
        }

        .weak-pct {
            font-size: 0.74rem;
            color: var(--muted);
        }

        .weak-bar-track {
            width: 100%;
            height: 8px;
            background: var(--cream-pill);
            border-radius: 999px;
            overflow: hidden;
            margin-top: 0.38rem;
        }

        .weak-bar-fill {
            height: 100%;
            background: linear-gradient(90deg, #3B3A35 0%, #161614 100%);
            border-radius: 999px;
            transform-origin: left center;
        }

        .attempt-row {
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 0.75rem;
            padding: 0.72rem 0;
            border-bottom: 1px solid var(--border);
            font-size: 0.82rem;
        }

        .attempt-row:last-child {
            border-bottom: none;
        }

        .attempt-title {
            font-weight: 600;
            color: var(--text);
        }

        .attempt-meta {
            font-size: 0.72rem;
            color: var(--muted);
            margin-top: 0.1rem;
        }

        .attempt-score-pill {
            font-size: 0.74rem;
            font-weight: 700;
            color: var(--text);
            background: var(--cream-soft);
            border: 1px solid var(--border);
            border-radius: 999px;
            padding: 0.22rem 0.72rem;
            white-space: nowrap;
        }

        ::-webkit-scrollbar {
            width: 6px;
            height: 6px;
        }
        ::-webkit-scrollbar-track {
            background: transparent;
        }
        ::-webkit-scrollbar-thumb {
            background: #D6D2C7;
            border-radius: 999px;
        }

        @keyframes bubblePopIn {
            0% { opacity: 0; transform: translateY(12px) scale(0.95); }
            70% { opacity: 1; transform: translateY(-2px) scale(1.01); }
            100% { opacity: 1; transform: translateY(0) scale(1); }
        }

        @keyframes barGrow {
            from { transform: scaleX(0); }
            to { transform: scaleX(1); }
        }

        @keyframes barGrowY {
            from { transform: scaleY(0); }
            to { transform: scaleY(1); }
        }

        @media (prefers-reduced-motion: no-preference) {
            .sm-card,
            .flashcard,
            .quiz-q-card,
            .quiz-result-correct,
            .quiz-result-wrong,
            .chat-bubble-user,
            .chat-bubble-assistant {
                animation: bubblePopIn var(--spring) both;
            }

            .weak-bar-fill {
                animation: barGrow 650ms var(--ease) both;
            }

            .score-bar-fill {
                animation: barGrowY 650ms var(--ease) both;
            }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )
