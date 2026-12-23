#!/usr/bin/env python3
"""Define index_range, which turns a page number into list indexes."""
from typing import Tuple


def index_range(page: int, page_size: int) -> Tuple[int, int]:
    """Return the start and end indexes of a page, counting pages from 1."""
    start = (page - 1) * page_size
    end = start + page_size
    return (start, end)
