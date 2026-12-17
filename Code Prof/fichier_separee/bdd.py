import pymongo

client = pymongo.MongoClient("mongodb://localhost:27017/")


def connect_db():
	db = client["jeu_video"]
	return db


def close_db():
	client.close()
