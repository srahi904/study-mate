import streamlit as st


def inject_custom_styles() -> None:
    """Inject the cute, lively, and readable cream + pastel AI StudyMate design system."""
    st.html(
        """
        <link rel="preconnect" href="https://fonts.googleapis.com">
        <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
        <link href="https://fonts.googleapis.com/css2?family=Fredoka:wght@500;600;700&family=Nunito:wght@400;500;600;700&display=swap" rel="stylesheet">
        <style>

        :root {
            color-scheme: light;
            --bg: #F7F1E6;
            --surface: #FFFCF5;
            --cream-soft: #F3EAD9;
            --cream-pill: #EFE4D1;
            --border: #E8DCC6;
            --border-strong: #D6C4A4;
            --text: #2B251D;
            --muted: #6E6151;
            --caramel: #A86B32;
            --primary: #A86B32;
            --primary-hover: #8F5826;
            --peach: #FFD3BA;
            --pink: #F9C6D1;
            --mint: #CDEAC0;
            --sky: #C8E3F5;
            --butter: #FFE59A;
            --correct-bg: #E7F7DF;
            --correct-border: #86C96E;
            --correct-text: #1F5122;
            --wrong-bg: #FDEAEA;
            --wrong-border: #E58C8C;
            --wrong-text: #7F1D1D;
            --shadow-soft: 0 3px 12px rgba(43, 37, 29, 0.05), 0 1px 2px rgba(43, 37, 29, 0.04);
            --shadow-float: 0 12px 28px rgba(43, 37, 29, 0.09), 0 3px 8px rgba(43, 37, 29, 0.04);
            --shadow-bubble: 0 4px 0 rgba(43, 37, 29, 0.08);
            --ease: 210ms cubic-bezier(0.22, 1, 0.36, 1);
            --spring: 420ms cubic-bezier(0.34, 1.56, 0.64, 1);
        }

        html, body, [class*="css"] {
            font-family: 'Nunito', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
            color: var(--text);
            -webkit-font-smoothing: antialiased;
            scroll-behavior: smooth;
        }

        h1, h2, h3, h4,
        .sm-wordmark-text,
        .sm-breadcrumb-file,
        .quiz-q-text,
        .metric-value,
        .sm-heading-doodle {
            font-family: 'Fredoka', 'Nunito', sans-serif !important;
            color: var(--text);
        }

        .stApp {
            background-color: var(--bg);
            background-repeat: no-repeat;
            background-attachment: fixed;
            background-image:
                radial-gradient(circle at 22% 14%, rgba(255, 211, 186, 0.45) 0 115px, transparent 117px),
                radial-gradient(circle at 88% 22%, rgba(200, 227, 245, 0.45) 0 88px, transparent 90px),
                radial-gradient(circle at 30% 82%, rgba(249, 198, 209, 0.42) 0 105px, transparent 107px),
                radial-gradient(circle at 84% 78%, rgba(205, 234, 192, 0.45) 0 82px, transparent 84px),
                radial-gradient(circle at 56% 50%, rgba(255, 229, 154, 0.42) 0 68px, transparent 70px);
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

        [data-testid="stMainBlockContainer"],
        [data-testid="stAppViewBlockContainer"],
        .block-container {
            max-width: 920px !important;
            width: 100% !important;
            margin-left: auto !important;
            margin-right: auto !important;
            padding: 0.7rem 1.6rem 3rem 1.6rem !important;
        }

        /* Sidebar */
        [data-testid="stSidebar"] {
            background: #FFFCF5 !important;
            border-right: 1.5px solid var(--border) !important;
            z-index: 2;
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
            background: var(--butter);
            color: var(--text);
            border: 2px solid var(--text);
            display: inline-flex;
            align-items: center;
            justify-content: center;
            font-family: 'Fredoka', 'Nunito', sans-serif;
            font-size: 0.95rem;
            font-weight: 700;
            box-shadow: 0 2px 0 var(--text);
        }

        .sm-wordmark-text {
            font-family: 'Fredoka', 'Nunito', sans-serif;
            font-size: 1.08rem;
            font-weight: 700;
            letter-spacing: -0.015em;
            color: var(--text);
        }

        .sm-wordmark-tag {
            display: none;
        }

        /* File uploader */
        [data-testid="stFileUploader"] {
            margin-bottom: 0.65rem;
        }

        [data-testid="stFileUploaderDropzone"] {
            background: #FFF9EE !important;
            border: 2px dashed var(--border-strong) !important;
            border-radius: 20px !important;
            padding: 0.95rem 0.75rem !important;
            transition: border-color var(--ease), background-color var(--ease), transform var(--spring) !important;
        }

        [data-testid="stFileUploaderDropzone"]:hover {
            border-color: var(--caramel) !important;
            background: #FFF4DF !important;
            transform: translateY(-2px);
        }

        /* Sidebar file card */
        .sm-file-card {
            background: var(--surface);
            border: 1.5px solid var(--border);
            border-radius: 18px;
            padding: 0.78rem 0.9rem;
            margin: 0.55rem 0 0.7rem 0;
            box-shadow: var(--shadow-soft);
        }

        .sm-file-top {
            display: flex;
            align-items: center;
            gap: 0.45rem;
        }

        .sm-file-dot {
            width: 9px;
            height: 9px;
            border-radius: 999px;
            background: var(--caramel);
            flex-shrink: 0;
        }

        .sm-file-name {
            font-size: 0.82rem;
            font-weight: 700;
            color: var(--text);
            white-space: nowrap;
            overflow: hidden;
            text-overflow: ellipsis;
        }

        .sm-file-meta {
            font-size: 0.73rem;
            color: var(--muted);
            margin-top: 0.22rem;
            padding-left: 0.9rem;
        }

        /* Slim header with waving cat */
        .sm-header {
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 0.85rem;
            padding: 0.55rem 1.1rem;
            margin-bottom: 0.85rem;
            background: var(--surface);
            border: 1.5px solid var(--border);
            border-radius: 26px;
            box-shadow: var(--shadow-soft);
            animation: cardPop 360ms var(--spring) both;
        }

        .sm-header-left {
            display: flex;
            align-items: center;
            gap: 0.65rem;
            min-width: 0;
        }

        .sm-breadcrumb {
            display: flex;
            align-items: center;
            flex-wrap: wrap;
            gap: 0.4rem;
            min-width: 0;
        }

        .sm-breadcrumb-label {
            font-size: 0.76rem;
            font-weight: 600;
            color: var(--muted);
        }

        .sm-breadcrumb-sep {
            color: var(--caramel);
            font-weight: 700;
        }

        .sm-breadcrumb-file {
            font-size: 0.95rem;
            font-weight: 600;
            color: var(--text);
            white-space: nowrap;
            overflow: hidden;
            text-overflow: ellipsis;
            max-width: 420px;
        }

        .sm-status-pill {
            display: inline-flex;
            align-items: center;
            gap: 0.38rem;
            background: var(--mint);
            border: 1.5px solid var(--text);
            border-radius: 999px;
            padding: 0.24rem 0.78rem;
            font-size: 0.74rem;
            font-weight: 700;
            color: var(--text);
            white-space: nowrap;
            flex-shrink: 0;
        }

        .sm-status-dot {
            width: 7px;
            height: 7px;
            border-radius: 999px;
            background: var(--caramel);
        }

        /* Mascot & doodle helpers */
        .sm-cat-wrap {
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            gap: 0.25rem;
        }

        .sm-cat-caption {
            font-size: 0.76rem;
            font-weight: 600;
            color: var(--muted);
        }

        .sm-tab-banner {
            display: flex;
            align-items: center;
            gap: 0.85rem;
            padding: 0.65rem 1rem;
            margin-bottom: 0.85rem;
            border-radius: 22px;
            border: 1.5px solid var(--border);
            background: var(--surface);
            box-shadow: var(--shadow-soft);
            animation: cardPop 380ms var(--spring) both;
        }

        .sm-tab-banner.tab-sky { background: linear-gradient(135deg, #FFFCF5 0%, #EAF4FC 100%); border-color: #B6D8EF; }
        .sm-tab-banner.tab-pink { background: linear-gradient(135deg, #FFFCF5 0%, #FCE7EC 100%); border-color: #F2B5C4; }
        .sm-tab-banner.tab-butter { background: linear-gradient(135deg, #FFFCF5 0%, #FFF4CF 100%); border-color: #F0D27A; }
        .sm-tab-banner.tab-peach { background: linear-gradient(135deg, #FFFCF5 0%, #FFE8DA 100%); border-color: #F4BE9E; }
        .sm-tab-banner.tab-mint { background: linear-gradient(135deg, #FFFCF5 0%, #E7F5E0 100%); border-color: #B3DBA0; }

        .sm-doodle-underline {
            display: inline-block;
            position: relative;
            font-family: 'Fredoka', 'Nunito', sans-serif;
            font-weight: 600;
            padding-bottom: 4px;
        }

        .sm-doodle-underline::after {
            content: "";
            position: absolute;
            left: 0;
            right: 0;
            bottom: 0;
            height: 6px;
            background-repeat: repeat-x;
            background-size: 16px 6px;
            background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='16' height='6' viewBox='0 0 16 6'%3E%3Cpath d='M0 3 Q4 0 8 3 T16 3' fill='none' stroke='%23A86B32' stroke-width='2' stroke-linecap='round'/%3E%3C/svg%3E");
        }

        .sm-doodle-marks {
            font-size: 0.78rem;
            color: var(--caramel);
            letter-spacing: 0.14em;
            user-select: none;
        }

        /* Buttons: bubbly & squish on press */
        .stButton > button,
        .stDownloadButton > button,
        [data-testid="stPopover"] > button,
        [data-testid="stFormSubmitButton"] > button {
            border-radius: 999px !important;
            font-family: 'Nunito', sans-serif !important;
            font-weight: 700 !important;
            font-size: 0.84rem !important;
            padding: 0.48rem 1.15rem !important;
            border: 1.5px solid var(--text) !important;
            background: var(--surface) !important;
            color: var(--text) !important;
            box-shadow: var(--shadow-bubble) !important;
            transition: transform var(--spring), background-color var(--ease), box-shadow var(--ease) !important;
        }

        .stButton > button[kind="primary"],
        [data-testid="stFormSubmitButton"] > button {
            background: var(--butter) !important;
            color: var(--text) !important;
            border: 1.5px solid var(--text) !important;
        }

        .stButton > button:hover,
        .stDownloadButton > button:hover,
        [data-testid="stPopover"] > button:hover,
        [data-testid="stFormSubmitButton"] > button:hover {
            transform: translateY(-2px) scale(1.02) !important;
            background: var(--peach) !important;
            color: var(--text) !important;
            box-shadow: 0 6px 0 rgba(43, 37, 29, 0.12) !important;
        }

        .stButton > button:active,
        .stDownloadButton > button:active,
        [data-testid="stPopover"] > button:active,
        [data-testid="stFormSubmitButton"] > button:active {
            transform: scale(0.93) translateY(1px) !important;
            box-shadow: 0 1px 0 rgba(43, 37, 29, 0.12) !important;
        }

        /* Segmented Pastel Bubble Tabs (Main area only) */
        [data-testid="stMain"] [data-testid="stRadio"]:not([data-testid="stForm"] [data-testid="stRadio"]) div[role="radiogroup"] {
            display: inline-flex !important;
            flex-wrap: wrap !important;
            gap: 6px !important;
            padding: 6px !important;
            background: var(--surface) !important;
            border: 1.5px solid var(--border) !important;
            border-radius: 999px !important;
            width: fit-content !important;
            max-width: 100% !important;
            box-shadow: var(--shadow-soft) !important;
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
            padding: 7px 17px !important;
            border-radius: 999px !important;
            background: transparent !important;
            border: 1.5px solid transparent !important;
            font-family: 'Fredoka', 'Nunito', sans-serif !important;
            font-size: 0.86rem !important;
            font-weight: 600 !important;
            color: var(--muted) !important;
            margin: 0 !important;
            transition: transform var(--spring), background-color var(--ease), color var(--ease), border-color var(--ease) !important;
        }

        [data-testid="stMain"] [data-testid="stRadio"]:not([data-testid="stForm"] [data-testid="stRadio"]) label:hover {
            color: var(--text) !important;
            background: var(--cream-soft) !important;
            transform: translateY(-2px);
        }

        [data-testid="stMain"] [data-testid="stRadio"]:not([data-testid="stForm"] [data-testid="stRadio"]) label:active {
            transform: scale(0.93) !important;
        }

        /* Individual pastel per tab when active */
        [data-testid="stMain"] [data-testid="stRadio"]:not([data-testid="stForm"] [data-testid="stRadio"]) label:nth-of-type(1):has(input:checked) {
            background: var(--sky) !important;
            border-color: var(--text) !important;
            color: var(--text) !important;
            box-shadow: 0 3px 0 rgba(43, 37, 29, 0.1) !important;
        }
        [data-testid="stMain"] [data-testid="stRadio"]:not([data-testid="stForm"] [data-testid="stRadio"]) label:nth-of-type(2):has(input:checked) {
            background: var(--pink) !important;
            border-color: var(--text) !important;
            color: var(--text) !important;
            box-shadow: 0 3px 0 rgba(43, 37, 29, 0.1) !important;
        }
        [data-testid="stMain"] [data-testid="stRadio"]:not([data-testid="stForm"] [data-testid="stRadio"]) label:nth-of-type(3):has(input:checked) {
            background: var(--butter) !important;
            border-color: var(--text) !important;
            color: var(--text) !important;
            box-shadow: 0 3px 0 rgba(43, 37, 29, 0.1) !important;
        }
        [data-testid="stMain"] [data-testid="stRadio"]:not([data-testid="stForm"] [data-testid="stRadio"]) label:nth-of-type(4):has(input:checked) {
            background: var(--peach) !important;
            border-color: var(--text) !important;
            color: var(--text) !important;
            box-shadow: 0 3px 0 rgba(43, 37, 29, 0.1) !important;
        }
        [data-testid="stMain"] [data-testid="stRadio"]:not([data-testid="stForm"] [data-testid="stRadio"]) label:nth-of-type(5):has(input:checked) {
            background: var(--mint) !important;
            border-color: var(--text) !important;
            color: var(--text) !important;
            box-shadow: 0 3px 0 rgba(43, 37, 29, 0.1) !important;
        }

        [data-testid="stMain"] [data-testid="stRadio"]:not([data-testid="stForm"] [data-testid="stRadio"]) label:has(input:checked) p {
            color: var(--text) !important;
        }

        /* Sidebar vertical radio list */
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
            padding: 0.45rem 0.7rem !important;
            border-radius: 12px !important;
            background: transparent !important;
            border: 1.5px solid transparent !important;
            font-size: 0.82rem !important;
            font-weight: 600 !important;
            color: var(--text) !important;
        }

        [data-testid="stSidebar"] [data-testid="stRadio"] label > div:first-child,
        [data-testid="stSidebar"] [data-testid="stRadio"] input[type="radio"] {
            display: inline-flex !important;
            width: auto !important;
            height: auto !important;
        }

        [data-testid="stSidebar"] [data-testid="stRadio"] label:has(input:checked) {
            background: var(--butter) !important;
            border-color: var(--border-strong) !important;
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
            border: 1.5px solid var(--border) !important;
            box-shadow: var(--shadow-soft) !important;
        }

        [data-testid="stTextInput"] div[data-baseweb="base-input"] {
            border: none !important;
            background: transparent !important;
        }

        [data-testid="stTextInputRootElement"]:focus-within,
        [data-testid="stTextInput"] div[data-baseweb="input"]:focus-within {
            border-color: var(--caramel) !important;
        }

        [data-testid="stTextInput"] input {
            background: transparent !important;
            color: var(--text) !important;
            font-size: 0.86rem !important;
            padding: 0.54rem 1.05rem !important;
        }

        /* Expander */
        [data-testid="stExpander"] {
            border-radius: 18px !important;
            border: 1.5px solid var(--border) !important;
            background: var(--surface) !important;
            overflow: hidden !important;
            margin-bottom: 0.65rem !important;
        }

        [data-testid="stExpander"] summary {
            font-size: 0.82rem !important;
            font-weight: 700 !important;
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
            padding: 0.3rem 0.82rem;
            border-radius: 999px;
            background: var(--surface);
            border: 1.5px solid var(--border);
            color: var(--text) !important;
            text-decoration: none !important;
            font-size: 0.77rem;
            font-weight: 700;
            box-shadow: var(--shadow-soft);
            transition: transform var(--spring), background-color var(--ease), border-color var(--ease);
        }

        .page-jump-pill:hover {
            background: var(--sky);
            border-color: var(--text);
            transform: translateY(-2px);
        }

        .page-jump-pill:active {
            transform: scale(0.93);
        }

        .page-jump-pill.active {
            background: var(--sky);
            border-color: var(--text);
        }

        /* Cards */
        .sm-card {
            background: var(--surface);
            border: 1.5px solid var(--border);
            border-radius: 24px;
            padding: 1.15rem 1.35rem;
            margin-bottom: 0.9rem;
            box-shadow: var(--shadow-soft);
            animation: cardPop 400ms var(--spring) both;
            transition: transform var(--spring), box-shadow var(--ease), border-color var(--ease);
        }

        .sm-card:hover {
            transform: translateY(-2px);
            box-shadow: var(--shadow-float);
            border-color: var(--border-strong);
        }

        @keyframes cardPop {
            0% { opacity: 0; transform: translateY(10px) scale(0.96); }
            70% { opacity: 1; transform: translateY(-2px) scale(1.01); }
            100% { opacity: 1; transform: translateY(0) scale(1); }
        }

        .page-card-head {
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 0.75rem;
            margin-bottom: 0.55rem;
            padding-bottom: 0.45rem;
            border-bottom: 1px dashed var(--border);
        }

        .page-card-title {
            font-family: 'Fredoka', 'Nunito', sans-serif;
            font-size: 0.95rem;
            font-weight: 600;
            color: var(--text);
        }

        .page-card-meta {
            background: var(--sky);
            border: 1px solid var(--border-strong);
            border-radius: 999px;
            padding: 0.16rem 0.6rem;
            font-size: 0.73rem;
            font-weight: 700;
            color: var(--text);
            flex-shrink: 0;
        }

        .page-card-body {
            font-size: 0.9rem;
            line-height: 1.66;
            color: var(--text);
            white-space: pre-wrap;
            word-break: break-word;
        }

        .search-hit {
            background: var(--butter);
            color: var(--text);
            border-radius: 6px;
            padding: 0 3px;
            font-weight: 700;
        }

        /* Speech-bubble Chat with tails */
        .chat-empty-state {
            text-align: center;
            padding: 2rem 1rem;
            color: var(--muted);
            font-size: 0.88rem;
            font-weight: 600;
        }

        .chat-row-user {
            display: flex;
            justify-content: flex-end;
            margin: 0.55rem 0;
            padding-right: 10px;
            animation: cardPop 340ms var(--spring) both;
        }

        .chat-bubble-user {
            position: relative;
            background: var(--peach);
            color: var(--text);
            border: 1.5px solid var(--text);
            border-radius: 22px 22px 8px 22px;
            padding: 0.68rem 1.05rem;
            max-width: 78%;
            font-size: 0.88rem;
            font-weight: 600;
            line-height: 1.5;
            box-shadow: 0 3px 0 rgba(43, 37, 29, 0.08);
        }

        .chat-bubble-user::after {
            content: "";
            position: absolute;
            right: -8px;
            bottom: 6px;
            width: 14px;
            height: 14px;
            background: var(--peach);
            border-right: 1.5px solid var(--text);
            border-bottom: 1.5px solid var(--text);
            border-bottom-right-radius: 12px;
            transform: rotate(-18deg) skewX(20deg);
        }

        .chat-row-assistant {
            display: flex;
            justify-content: flex-start;
            margin: 0.55rem 0;
            padding-left: 10px;
            animation: cardPop 360ms var(--spring) both;
        }

        .chat-bubble-assistant {
            position: relative;
            background: var(--surface);
            color: var(--text);
            border: 1.5px solid var(--border-strong);
            border-radius: 22px 22px 22px 8px;
            padding: 0.78rem 1.1rem;
            max-width: 82%;
            font-size: 0.88rem;
            line-height: 1.58;
            box-shadow: var(--shadow-soft);
        }

        .chat-bubble-assistant::after {
            content: "";
            position: absolute;
            left: -8px;
            bottom: 6px;
            width: 14px;
            height: 14px;
            background: var(--surface);
            border-left: 1.5px solid var(--border-strong);
            border-bottom: 1.5px solid var(--border-strong);
            border-bottom-left-radius: 12px;
            transform: rotate(18deg) skewX(-20deg);
        }

        /* Flashcards */
        .flashcard-grid {
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(250px, 1fr));
            gap: 0.9rem;
            margin-top: 0.4rem;
        }

        .flashcard {
            background: var(--surface);
            border: 1.5px solid var(--border);
            border-radius: 22px;
            padding: 1rem 1.1rem;
            box-shadow: var(--shadow-soft);
            display: flex;
            flex-direction: column;
            justify-content: space-between;
            gap: 0.7rem;
            animation: cardPop 400ms var(--spring) both;
            transition: transform var(--spring), border-color var(--ease);
        }

        .flashcard:hover {
            transform: translateY(-3px);
            border-color: var(--caramel);
        }

        .flashcard-top {
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 0.5rem;
            margin-bottom: 0.45rem;
        }

        .flashcard-label {
            font-size: 0.7rem;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.04em;
            color: var(--caramel);
        }

        .flashcard-tag {
            background: var(--butter);
            border: 1px solid var(--border-strong);
            border-radius: 999px;
            padding: 0.14rem 0.58rem;
            font-size: 0.7rem;
            font-weight: 700;
            color: var(--text);
        }

        .flashcard-front {
            font-family: 'Fredoka', 'Nunito', sans-serif;
            font-size: 0.94rem;
            font-weight: 500;
            color: var(--text);
            line-height: 1.45;
        }

        .flashcard-flip summary {
            cursor: pointer;
            font-size: 0.78rem;
            font-weight: 700;
            color: var(--caramel);
            list-style: none;
        }

        .flashcard-back {
            margin-top: 0.48rem;
            padding-top: 0.48rem;
            border-top: 1px dashed var(--border);
            font-size: 0.84rem;
            color: var(--text);
            line-height: 1.5;
        }

        /* Quiz */
        .quiz-q-card {
            background: var(--surface);
            border: 1.5px solid var(--border);
            border-radius: 22px;
            padding: 0.95rem 1.2rem;
            margin: 0.75rem 0 0.45rem 0;
            box-shadow: var(--shadow-soft);
            animation: cardPop 360ms var(--spring) both;
        }

        .quiz-q-meta {
            font-size: 0.75rem;
            font-weight: 700;
            color: var(--caramel);
            margin-bottom: 0.28rem;
        }

        .quiz-q-text {
            font-size: 0.98rem;
            font-weight: 600;
            color: var(--text);
            line-height: 1.45;
        }

        .quiz-result-correct {
            background: var(--correct-bg);
            border: 1.5px solid var(--correct-border);
            color: var(--correct-text);
            border-radius: 20px;
            padding: 0.85rem 1.05rem;
            margin-bottom: 0.6rem;
            font-size: 0.86rem;
            line-height: 1.5;
        }

        .quiz-result-wrong {
            background: var(--wrong-bg);
            border: 1.5px solid var(--wrong-border);
            color: var(--wrong-text);
            border-radius: 20px;
            padding: 0.85rem 1.05rem;
            margin-bottom: 0.6rem;
            font-size: 0.86rem;
            line-height: 1.5;
        }

        /* One-shot CSS confetti burst for good quiz score (>= 60%) */
        .sm-confetti-wrap {
            position: relative;
            overflow: hidden;
        }

        .sm-confetti-dot {
            position: absolute;
            width: 8px;
            height: 8px;
            border-radius: 999px;
            top: 50%;
            left: 50%;
            opacity: 0;
            pointer-events: none;
            animation: smConfettiBurst 1100ms cubic-bezier(0.2, 0.8, 0.3, 1) 1 forwards;
        }

        .sm-confetti-dot.c1 { background: var(--peach); --tx: -120px; --ty: -42px; }
        .sm-confetti-dot.c2 { background: var(--pink); --tx: -75px; --ty: -56px; animation-delay: 40ms; }
        .sm-confetti-dot.c3 { background: var(--butter); --tx: -25px; --ty: -62px; animation-delay: 70ms; }
        .sm-confetti-dot.c4 { background: var(--mint); --tx: 35px; --ty: -60px; animation-delay: 30ms; }
        .sm-confetti-dot.c5 { background: var(--sky); --tx: 85px; --ty: -50px; animation-delay: 60ms; }
        .sm-confetti-dot.c6 { background: var(--caramel); --tx: 130px; --ty: -36px; animation-delay: 90ms; }
        .sm-confetti-dot.c7 { background: var(--pink); --tx: -105px; --ty: 34px; animation-delay: 50ms; }
        .sm-confetti-dot.c8 { background: var(--mint); --tx: 110px; --ty: 36px; animation-delay: 80ms; }

        @keyframes smConfettiBurst {
            0% { opacity: 1; transform: translate(0, 0) scale(0.5); }
            65% { opacity: 1; transform: translate(var(--tx), var(--ty)) scale(1.15); }
            100% { opacity: 0; transform: translate(var(--tx), calc(var(--ty) + 18px)) scale(0.7); }
        }

        /* Progress Dashboard */
        .metric-label {
            font-size: 0.76rem;
            font-weight: 700;
            color: var(--muted);
            margin-bottom: 0.2rem;
        }

        .metric-value {
            font-size: 1.48rem;
            font-weight: 700;
            color: var(--text);
            line-height: 1.2;
        }

        .metric-sub {
            font-size: 0.74rem;
            color: var(--muted);
            margin-top: 0.2rem;
        }

        .score-chart {
            display: flex;
            align-items: flex-end;
            gap: 0.75rem;
            height: 148px;
            padding-top: 0.85rem;
        }

        .score-bar-col {
            flex: 1;
            display: flex;
            flex-direction: column;
            align-items: center;
            height: 100%;
            justify-content: flex-end;
            gap: 0.3rem;
        }

        .score-bar-val {
            font-size: 0.72rem;
            font-weight: 700;
            color: var(--text);
        }

        .score-bar-track {
            width: 100%;
            max-width: 40px;
            flex: 1;
            background: var(--cream-soft);
            border: 1px solid var(--border);
            border-radius: 999px;
            display: flex;
            align-items: flex-end;
            overflow: hidden;
        }

        .score-bar-fill {
            width: 100%;
            background: linear-gradient(180deg, var(--mint) 0%, #98D684 100%);
            border-radius: 999px;
            transition: height 500ms var(--spring);
        }

        .score-bar-lbl {
            font-size: 0.7rem;
            font-weight: 600;
            color: var(--muted);
        }

        .weak-row {
            margin-bottom: 0.7rem;
        }

        .weak-head {
            display: flex;
            justify-content: space-between;
            font-size: 0.8rem;
            font-weight: 600;
            margin-bottom: 0.25rem;
        }

        .weak-pct {
            color: var(--caramel);
            font-weight: 700;
        }

        .weak-bar-track {
            width: 100%;
            height: 9px;
            background: var(--cream-soft);
            border-radius: 999px;
            overflow: hidden;
        }

        .weak-bar-fill {
            height: 100%;
            background: var(--peach);
            border-radius: 999px;
        }

        .attempt-row {
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 0.75rem;
            padding: 0.55rem 0;
            border-bottom: 1px dashed var(--border);
        }

        .attempt-row:last-child {
            border-bottom: none;
        }

        .attempt-title {
            font-size: 0.82rem;
            font-weight: 700;
            color: var(--text);
        }

        .attempt-meta {
            font-size: 0.72rem;
            color: var(--muted);
        }

        .attempt-score-pill {
            background: var(--mint);
            border: 1px solid var(--border-strong);
            border-radius: 999px;
            padding: 0.2rem 0.65rem;
            font-size: 0.74rem;
            font-weight: 700;
            color: var(--text);
            white-space: nowrap;
        }

        /* Responsive adjustments for narrow screens */
        @media (max-width: 640px) {
            [data-testid="stMainBlockContainer"],
            [data-testid="stAppViewBlockContainer"],
            .block-container {
                padding: 0.5rem 0.85rem 2.2rem 0.85rem !important;
            }
            .sm-header {
                flex-wrap: wrap;
                padding: 0.5rem 0.8rem;
            }
            .sm-breadcrumb-file {
                max-width: 180px;
            }
            .sm-tab-banner {
                padding: 0.55rem 0.8rem;
            }
            .chat-bubble-user,
            .chat-bubble-assistant {
                max-width: 90%;
            }
        }

        @media (prefers-reduced-motion: reduce) {
            *, *::before, *::after {
                animation-duration: 0.01ms !important;
                animation-iteration-count: 1 !important;
                transition-duration: 0.01ms !important;
            }
        }

        .stApp {
            background-color: #F7F1E6;
            background-repeat: repeat;
            background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='240' height='240'%3E%3Cg fill='%23A86B32' opacity='.13'%3E%3Cellipse cx='40' cy='48' rx='11' ry='9'/%3E%3Ccircle cx='26' cy='36' r='5'/%3E%3Ccircle cx='35' cy='29' r='5'/%3E%3Ccircle cx='47' cy='29' r='5'/%3E%3Ccircle cx='55' cy='37' r='5'/%3E%3C/g%3E%3Cg fill='none' stroke='%23A86B32' stroke-width='2' stroke-linecap='round' stroke-linejoin='round' opacity='.17'%3E%3Cpath d='M140 70 L142 48 L154 58 Q162 55 170 58 L182 48 L184 70 Q184 88 162 88 Q140 88 140 70 Z'/%3E%3Cpath d='M152 70 h1 M171 70 h1 M157 77 q3 4 5 0 q2 4 5 0'/%3E%3Cpath d='M48 168 q18 -18 38 0 q-20 18 -38 0 M86 168 l13 -10 v20 Z M58 165 h1'/%3E%3Cpath d='M180 172 c-8 -14 -26 0 0 18 c26 -18 8 -32 0 -18'/%3E%3C/g%3E%3C/svg%3E");
            background-size: 240px 240px;
        }

        /* sidebar kholne wala button wapas dikhane ke liye */
        header[data-testid="stHeader"] {
            height: 3rem !important;
            min-height: 3rem !important;
        }
        </style>
        """
    )
