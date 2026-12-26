#!/usr/bin/env python3
"""
Module that inserts a new document in a MongoDB collection.
"""


def insert_school(mongo_collection, **kwargs):
    """
    Insert a new document based on kwargs and return its new _id.
    """
    # kwargs is already a dictionary, which is what insert_one() needs
    result = mongo_collection.insert_one(kwargs)

    return result.inserted_id
