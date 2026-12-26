#!/usr/bin/env python3
"""
Module that lists all documents in a MongoDB collection.
"""


def list_all(mongo_collection):
    """
    Return a list of all documents in the collection,
    or an empty list if there are no documents.
    """
    # find() returns a cursor, so convert it to a real list
    return list(mongo_collection.find())
