from typing import Optional
import os
from pymongo import MongoClient
 


def get_mongo_client(uri: Optional[str] = None):

    uri = uri or os.getenv('MONGO_URI')
    if uri is None:
        raise ValueError('MONGO_URI not provided.')
    if MongoClient is None:
        raise RuntimeError('pymongo is not installed.')
    return MongoClient(uri)


def get_collection(db_name: str, collection_name: str, uri: Optional[str] = None):
    client = get_mongo_client(uri)
    return client[db_name][collection_name]


if __name__ == '__main__':
    print('This is a helper module. Import functions in your scripts or notebooks.')
