# CRUD Operations for MongoDB

from pymongo import MongoClient
from bson.objectid import ObjectId

class AnimalShelter(object):
    """ CRUD operations for Animal collection in MongoDB """

    def __init__(self, user, password, host, port, db, col):
        # Initializing the MongoClient. This helps to access the MongoDB
        # databases and collections.
        #
        # Initialize Connection
        #
        connection_string = f"mongodb://{user}:{password}@{host}:{port}/"
        self.client = MongoClient(connection_string)
        self.database = self.client[db]
        self.collection = self.database[col]

    # Create method to implement the C in CRUD.
    def create(self, data):
        """
        Insert a document into a specified MongoDB database and collection.

        Args:
            data: A set of key/value pairs in the data type acceptable to
                  the MongoDB driver insert API call

        Returns:
            True if successful insert, else False
        """
        if data is not None:
            result = self.collection.insert_one(data)
            return True if result.inserted_id else False
        else:
            return False

    # Read method to implement the R in CRUD.
    def read(self, query):
        """
        Query for documents from a specified MongoDB database and collection.

        Args:
            query: Key/value lookup pair to use with the MongoDB driver find API call

        Returns:
            Result in a list if the command is successful, else an empty list
        """
        if query is not None:
            cursor = self.collection.find(query)
            result = list(cursor)
            return result
        else:
            return []

    # Update method to implement the U in CRUD.
    def update(self, query, new_values):
        """
        Update document(s) in a specified MongoDB database and collection.

        Args:
            query: Key/value lookup pair to identify the document(s) to update
            new_values: Key/value pairs of fields to update

        Returns:
            Number of documents modified if successful, else 0
        """
        if query is not None and new_values is not None:
            result = self.collection.update_many(query, {"$set": new_values})
            return result.modified_count
        else:
            return 0

    # Delete method to implement the D in CRUD.
    def delete(self, query):
        """
        Delete document(s) from a specified MongoDB database and collection.

        Args:
            query: Key/value lookup pair to identify the document(s) to delete

        Returns:
            Number of documents deleted if successful, else 0
        """
        if query is not None:
            result = self.collection.delete_many(query)
            return result.deleted_count
        else:
            return 0
