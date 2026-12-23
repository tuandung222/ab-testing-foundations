"""Chia nhóm bằng hàm băm, theo lớp."""

from __future__ import annotations

import hashlib


def bucket(user_id: str, layer: str, buckets: int = 1000) -> int:
    """Người dùng luôn rơi vào cùng một ô trong một lớp; các lớp khác nhau độc lập với nhau."""
    digest = hashlib.sha256(f"{layer}:{user_id}".encode()).digest()
    return int.from_bytes(digest[:8], "big") % buckets


def variant(user_id: str, layer: str, share: float = 0.5, buckets: int = 1000) -> str:
    return "B" if bucket(user_id, layer, buckets) < share * buckets else "A"
