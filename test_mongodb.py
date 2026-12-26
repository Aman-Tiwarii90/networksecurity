from pymongo import MongoClient
uri = "mongodb+srv://tiiwariiiaman_db_user:Aman7614@cluster0.kqv2c5f.mongodb.net/"
client = MongoClient(uri)
try:
    client.admin.command("ping")
    print("Connected successfully")
    client.close()

except Exception as e:
    raise Exception(
        "The following error occurred: ", e)