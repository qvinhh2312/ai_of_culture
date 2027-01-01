"""Chuẩn hóa chuỗi tiếng Việt để tìm kiếm không dấu (M2)."""

from __future__ import annotations

import re
import unicodedata

_WHITESPACE_RE = re.compile(r"\s+")


def normalize_vi(text: str) -> str:
    """Chuyển về chữ thường, bỏ dấu tiếng Việt và chuẩn hóa khoảng trắng."""
    if not text:
        return ""
    decomposed = unicodedata.normalize("NFD", text.strip().lower())
    without_marks = "".join(ch for ch in decomposed if unicodedata.category(ch) != "Mn")
    without_marks = without_marks.replace("đ", "d").replace("Đ", "d")
    return _WHITESPACE_RE.sub(" ", without_marks).strip()
