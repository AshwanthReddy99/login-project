from pymongo import MongoClient
import certifi

connection_string = "mongodb+srv://reddyashwanth1234_db_user:LwxGiBrPKh9qjKNv@cluster0.n4lkl5x.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"

client = MongoClient(
    connection_string,
    tls=True,
    tlsCAFile=certifi.where()
)

db = client["RK_IT"]

users = db["Users"]

users.insert_one({
    "username": "admin",
    "password": "1234"
})

print("User added successfully!")