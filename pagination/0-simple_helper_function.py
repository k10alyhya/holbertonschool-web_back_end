#!/usr/bin/env python3
"""
Module that provides a helper function to calculate pagination indexes.
"""


def index_range(page: int, page_size: int) -> tuple:
    """
    Return a tuple with the start index and the end index
    for the given page number and page size.
    """
    start = (page - 1) * page_size
    end = start + page_size

    return (start, end)
