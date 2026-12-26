#!/usr/bin/env python3
"""
Module that changes the topics of a school document.
"""


def update_topics(mongo_collection, name, topics):
    """
    Change all topics of the school documents that have the given name.
    """
    # $set changes only the topics and keeps the other attributes
    mongo_collection.update_many(
        {"name": name},
        {"$set": {"topics": topics}}
    )
