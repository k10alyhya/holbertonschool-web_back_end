#!/usr/bin/env python3
"""
Module that provides some stats about Nginx logs stored in MongoDB.
"""
from pymongo import MongoClient


def log_stats(mongo_collection):
    """
    Print the number of logs, the number of logs for each method
    and the number of status checks.
    """
    # An empty filter counts all documents
    print("{} logs".format(mongo_collection.count_documents({})))

    print("Methods:")
    for method in ["GET", "POST", "PUT", "PATCH", "DELETE"]:
        count = mongo_collection.count_documents({"method": method})
        print("\tmethod {}: {}".format(method, count))

    # Both conditions must match
    status_check = mongo_collection.count_documents(
        {"method": "GET", "path": "/status"}
    )
    print("{} status check".format(status_check))


if __name__ == "__main__":
    client = MongoClient('mongodb://127.0.0.1:27017')
    log_stats(client.logs.nginx)
