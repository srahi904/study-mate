"""Original hand-drawn doodle cat mascot rendered as base64 SVG <img> data URIs."""

import base64
from functools import lru_cache
import html

CAT_POSES = (
    "waving",
    "reading",
    "chatting",
    "writing",
    "thinking",
    "celebrating",
    "encouraging",
    "sleeping",
)

_SVG_STYLE = """
<style>
  .cat-eye {
    transform-origin: center;
    transform-box: fill-box;
    animation: catBlink 4.2s ease-in-out infinite;
  }
  .cat-tail {
    transform-origin: 84px 95px;
    animation: tailSway 2.8s ease-in-out infinite;
  }
  .cat-float {
    animation: propFloat 2.6s ease-in-out infinite;
  }
  @keyframes catBlink {
    0%, 44%, 48%, 94%, 100% { transform: scaleY(1); }
    46%, 96% { transform: scaleY(0.12); }
  }
  @keyframes tailSway {
    0%, 100% { transform: rotate(-4deg); }
    50% { transform: rotate(7deg); }
  }
  @keyframes propFloat {
    0%, 100% { transform: translateY(0px); }
    50% { transform: translateY(-2.5px); }
  }
  @media (prefers-reduced-motion: reduce) {
    .cat-eye, .cat-tail, .cat-float { animation: none !important; }
  }
</style>
"""


def _base_cat(
    *,
    eyes_svg: str,
    mouth_svg: str = '<path d="M55 61 Q57.5 64 60 61 Q62.5 64 65 61" fill="none" stroke="#2B251D" stroke-width="2.2" stroke-linecap="round"/>',
    arms_svg: str = "",
    prop_svg: str = "",
    tail_d: str = "M84 95 C98 92, 106 78, 99 69 C94 63, 88 70, 93 76",
    head_shift: str = "",
) -> str:
    """Build a wobbly hand-drawn doodle cat SVG with consistent proportions."""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="StudyMate doodle cat">
  {_SVG_STYLE}
  <!-- Curly tail -->
  <path class="cat-tail" d="{tail_d}" fill="none" stroke="#2B251D" stroke-width="3.2" stroke-linecap="round"/>

  <!-- Body -->
  <path d="M38 76 C34 90, 35 104, 46 106 C56 108, 66 108, 75 106 C85 104, 86 90, 82 76 Z"
        fill="#FFFCF5" stroke="#2B251D" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/>
  <!-- Belly patch -->
  <ellipse cx="60" cy="93" rx="12" ry="9" fill="#FFE59A" opacity="0.55"/>

  <g {head_shift}>
    <!-- Ears -->
    <path d="M36 45 C34 31, 38 22, 47 32 Z" fill="#FFFCF5" stroke="#2B251D" stroke-width="2.6" stroke-linejoin="round"/>
    <path d="M84 45 C86 31, 82 22, 73 32 Z" fill="#FFFCF5" stroke="#2B251D" stroke-width="2.6" stroke-linejoin="round"/>
    <path d="M39 41 C38 33, 41 29, 45 34 Z" fill="#F9C6D1"/>
    <path d="M81 41 C82 33, 79 29, 75 34 Z" fill="#F9C6D1"/>

    <!-- Wobbly round head -->
    <path d="M33 54 C32 38, 44 31, 60 31 C76 31, 88 38, 87 54 C86 68, 75 74, 60 74 C45 74, 34 68, 33 54 Z"
          fill="#FFFCF5" stroke="#2B251D" stroke-width="2.6" stroke-linejoin="round"/>

    <!-- Pink cheeks -->
    <ellipse cx="42" cy="59" rx="5.2" ry="3.3" fill="#F9C6D1" opacity="0.9"/>
    <ellipse cx="78" cy="59" rx="5.2" ry="3.3" fill="#F9C6D1" opacity="0.9"/>

    <!-- Whiskers -->
    <path d="M26 55 L34 56 M25 61 L34 60 M86 56 L94 55 M86 60 L95 61" stroke="#2B251D" stroke-width="1.9" stroke-linecap="round"/>

    <!-- Eyes & mouth -->
    {eyes_svg}
    {mouth_svg}
  </g>

  <!-- Arms & props -->
  {arms_svg}
  {prop_svg}
</svg>"""


_DOT_EYES = """
  <circle class="cat-eye" cx="48" cy="52" r="2.9" fill="#2B251D"/>
  <circle class="cat-eye" cx="72" cy="52" r="2.9" fill="#2B251D"/>
"""


def _build_pose_svg(pose: str) -> str:
    if pose == "waving":
        return _base_cat(
            eyes_svg=_DOT_EYES,
            arms_svg="""
              <path d="M38 80 C26 76, 20 64, 26 57 C30 53, 36 59, 34 67" fill="#FFFCF5" stroke="#2B251D" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>
              <path d="M81 82 C87 88, 86 96, 79 96" fill="#FFFCF5" stroke="#2B251D" stroke-width="2.6" stroke-linecap="round"/>
            """,
            prop_svg="""
              <path class="cat-float" d="M20 42 L22 46 L26 47 L22 49 L20 53 L18 49 L14 47 L18 46 Z" fill="#FFE59A" stroke="#2B251D" stroke-width="1.6" stroke-linejoin="round"/>
            """,
        )

    if pose == "reading":
        return _base_cat(
            eyes_svg="""
              <circle class="cat-eye" cx="48" cy="53" r="2.8" fill="#2B251D"/>
              <circle class="cat-eye" cx="72" cy="53" r="2.8" fill="#2B251D"/>
            """,
            arms_svg="""
              <path d="M38 82 C34 90, 41 94, 46 91" fill="#FFFCF5" stroke="#2B251D" stroke-width="2.5" stroke-linecap="round"/>
              <path d="M82 82 C86 90, 79 94, 74 91" fill="#FFFCF5" stroke="#2B251D" stroke-width="2.5" stroke-linecap="round"/>
            """,
            prop_svg="""
              <path d="M40 82 L60 85 L80 82 L82 103 L60 106 L38 103 Z" fill="#C8E3F5" stroke="#2B251D" stroke-width="2.4" stroke-linejoin="round"/>
              <path d="M60 85 L60 106" stroke="#2B251D" stroke-width="2.1" stroke-linecap="round"/>
              <path d="M45 89 L55 90 M45 95 L55 96 M65 90 L75 89 M65 96 L75 95" stroke="#2B251D" stroke-width="1.6" stroke-linecap="round"/>
            """,
        )

    if pose == "chatting":
        return _base_cat(
            eyes_svg=_DOT_EYES,
            arms_svg="""
              <path d="M39 81 C35 89, 41 95, 46 92" fill="#FFFCF5" stroke="#2B251D" stroke-width="2.5" stroke-linecap="round"/>
              <path d="M81 81 C85 89, 79 95, 74 92" fill="#FFFCF5" stroke="#2B251D" stroke-width="2.5" stroke-linecap="round"/>
            """,
            prop_svg="""
              <g class="cat-float">
                <path d="M85 18 C85 11, 113 11, 113 24 C113 35, 96 36, 91 34 L84 39 L87 32 C85 29, 85 23, 85 18 Z"
                      fill="#F9C6D1" stroke="#2B251D" stroke-width="2.2" stroke-linejoin="round"/>
                <circle cx="94" cy="24" r="1.7" fill="#2B251D"/>
                <circle cx="99.5" cy="24" r="1.7" fill="#2B251D"/>
                <circle cx="105" cy="24" r="1.7" fill="#2B251D"/>
              </g>
            """,
        )

    if pose == "writing":
        return _base_cat(
            eyes_svg=_DOT_EYES,
            arms_svg="""
              <path d="M39 82 C36 90, 42 94, 47 91" fill="#FFFCF5" stroke="#2B251D" stroke-width="2.5" stroke-linecap="round"/>
              <path d="M82 81 C89 83, 91 90, 84 93" fill="#FFFCF5" stroke="#2B251D" stroke-width="2.5" stroke-linecap="round"/>
            """,
            prop_svg="""
              <rect x="42" y="83" width="32" height="24" rx="4" fill="#FFE59A" stroke="#2B251D" stroke-width="2.3"/>
              <path d="M48 90 L67 90 M48 96 L64 96 M48 101 L60 101" stroke="#2B251D" stroke-width="1.6" stroke-linecap="round"/>
              <path d="M77 94 L92 78 L96 82 L81 98 L75 100 Z" fill="#FFD3BA" stroke="#2B251D" stroke-width="2" stroke-linejoin="round"/>
            """,
        )

    if pose == "thinking":
        return _base_cat(
            eyes_svg="""
              <circle class="cat-eye" cx="48" cy="50" r="2.8" fill="#2B251D"/>
              <circle class="cat-eye" cx="72" cy="50" r="2.8" fill="#2B251D"/>
            """,
            mouth_svg='<path d="M57 62 Q60 60 63 62" fill="none" stroke="#2B251D" stroke-width="2.2" stroke-linecap="round"/>',
            arms_svg="""
              <path d="M41 81 C37 89, 43 95, 48 92" fill="#FFFCF5" stroke="#2B251D" stroke-width="2.5" stroke-linecap="round"/>
              <path d="M79 81 C75 74, 70 70, 66 72" fill="#FFFCF5" stroke="#2B251D" stroke-width="2.5" stroke-linecap="round"/>
            """,
            prop_svg="""
              <g class="cat-float">
                <circle cx="91" cy="36" r="2.5" fill="#FFD3BA" stroke="#2B251D" stroke-width="1.8"/>
                <circle cx="97" cy="27" r="4" fill="#FFD3BA" stroke="#2B251D" stroke-width="1.8"/>
                <circle cx="105" cy="17" r="8.5" fill="#FFD3BA" stroke="#2B251D" stroke-width="2"/>
                <text x="105" y="21" text-anchor="middle" font-size="11" font-weight="700" font-family="Fredoka, sans-serif" fill="#2B251D">?</text>
              </g>
            """,
        )

    if pose == "celebrating":
        return _base_cat(
            eyes_svg="""
              <path d="M44 53 Q48 48 52 53" fill="none" stroke="#2B251D" stroke-width="2.5" stroke-linecap="round"/>
              <path d="M68 53 Q72 48 76 53" fill="none" stroke="#2B251D" stroke-width="2.5" stroke-linecap="round"/>
            """,
            mouth_svg='<path d="M55 60 Q60 66 65 60" fill="#F9C6D1" stroke="#2B251D" stroke-width="2.2" stroke-linecap="round"/>',
            arms_svg="""
              <path d="M38 78 C27 70, 24 58, 30 53" fill="#FFFCF5" stroke="#2B251D" stroke-width="2.6" stroke-linecap="round"/>
              <path d="M82 78 C93 70, 96 58, 90 53" fill="#FFFCF5" stroke="#2B251D" stroke-width="2.6" stroke-linecap="round"/>
            """,
            prop_svg="""
              <g class="cat-float">
                <path d="M21 24 L23 28 L27 29 L23 31 L21 35 L19 31 L15 29 L19 28 Z" fill="#FFE59A" stroke="#2B251D" stroke-width="1.6" stroke-linejoin="round"/>
                <path d="M100 26 L102 30 L106 31 L102 33 L100 37 L98 33 L94 31 L98 30 Z" fill="#CDEAC0" stroke="#2B251D" stroke-width="1.6" stroke-linejoin="round"/>
                <circle cx="60" cy="14" r="3" fill="#F9C6D1" stroke="#2B251D" stroke-width="1.5"/>
              </g>
            """,
        )

    if pose == "encouraging":
        return _base_cat(
            eyes_svg=_DOT_EYES,
            mouth_svg='<path d="M55 61 Q60 65 65 61" fill="none" stroke="#2B251D" stroke-width="2.2" stroke-linecap="round"/>',
            arms_svg="""
              <path d="M39 81 C37 89, 45 92, 51 89" fill="#FFFCF5" stroke="#2B251D" stroke-width="2.5" stroke-linecap="round"/>
              <path d="M81 81 C83 89, 75 92, 69 89" fill="#FFFCF5" stroke="#2B251D" stroke-width="2.5" stroke-linecap="round"/>
            """,
            prop_svg="""
              <path class="cat-float" d="M60 99 C50 91, 47 83, 53 79 C57 77, 60 81, 60 83 C60 81, 63 77, 67 79 C73 83, 70 91, 60 99 Z"
                    fill="#F9C6D1" stroke="#2B251D" stroke-width="2.2" stroke-linejoin="round"/>
            """,
        )

    # sleeping
    return _base_cat(
        head_shift='transform="translate(0, 7)"',
        eyes_svg="""
          <path d="M44 53 Q48 56 52 53" fill="none" stroke="#2B251D" stroke-width="2.4" stroke-linecap="round"/>
          <path d="M68 53 Q72 56 76 53" fill="none" stroke="#2B251D" stroke-width="2.4" stroke-linecap="round"/>
        """,
        mouth_svg='<circle cx="60" cy="61" r="2.2" fill="#F9C6D1" stroke="#2B251D" stroke-width="1.8"/>',
        arms_svg="""
          <path d="M40 86 C42 94, 50 96, 54 91" fill="#FFFCF5" stroke="#2B251D" stroke-width="2.4" stroke-linecap="round"/>
          <path d="M80 86 C78 94, 70 96, 66 91" fill="#FFFCF5" stroke="#2B251D" stroke-width="2.4" stroke-linecap="round"/>
        """,
        tail_d="M82 99 C98 102, 102 88, 92 84",
        prop_svg="""
          <g class="cat-float">
            <text x="90" y="34" font-size="11" font-weight="700" font-family="Fredoka, sans-serif" fill="#2B251D">z</text>
            <text x="99" y="24" font-size="14" font-weight="700" font-family="Fredoka, sans-serif" fill="#A86B32">Z</text>
          </g>
        """,
    )


@lru_cache(maxsize=16)
def cat_data_uri(pose: str = "waving") -> str:
    """Return a base64 SVG data URI for the given doodle cat pose."""
    normalized = pose if pose in CAT_POSES else "waving"
    svg = _build_pose_svg(normalized)
    encoded = base64.b64encode(svg.encode("utf-8")).decode("ascii")
    return f"data:image/svg+xml;base64,{encoded}"


def cat_img_html(pose: str = "waving", size: int = 64, alt: str = "StudyMate cat", extra_class: str = "") -> str:
    """Return an <img> tag with base64 SVG data URI so Streamlit never strips it."""
    uri = cat_data_uri(pose)
    cls = f'sm-cat-img {extra_class}'.strip()
    return (
        f'<img src="{uri}" alt="{html.escape(alt)}" '
        f'class="{html.escape(cls)}" width="{int(size)}" height="{int(size)}" '
        f'style="width:{int(size)}px;height:{int(size)}px;object-fit:contain;flex-shrink:0;pointer-events:none;"/>'
    )


def render_cat(pose: str = "waving", size: int = 68, caption: str = "") -> None:
    """Render the doodle cat centered with an optional short caption."""
    import streamlit as st

    cap_html = f'<div class="sm-cat-caption">{html.escape(caption)}</div>' if caption else ""
    st.markdown(
        f'<div class="sm-cat-wrap">{cat_img_html(pose, size=size)}{cap_html}</div>',
        unsafe_allow_html=True,
    )
