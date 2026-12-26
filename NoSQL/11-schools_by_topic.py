#!/usr/bin/env python3
"""
Module that finds schools by a specific topic.
"""


def schools_by_topic(mongo_collection, topic):
    """
    Return the list of schools that have the given topic.
    """
    # MongoDB checks if the topic is one of the values in the topics list
    return list(mongo_collection.find({"topics": topic}))
