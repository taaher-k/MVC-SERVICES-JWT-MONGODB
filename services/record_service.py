from models.database import records_collection
from bson import ObjectId

def get_user_records(username):
    return list(records_collection.find({"owner": username}))

def add_record(name, phone, username):
    records_collection.insert_one({
        "name": name,
        "phone": phone,
        "owner": username
    })

def update_record(id, name, phone, username):
    records_collection.update_one(
        {"_id": ObjectId(id), "owner": username},
        {"$set": {"name": name, "phone": phone}}
    )

def delete_record(id, username):
    records_collection.delete_one(
        {"_id": ObjectId(id), "owner": username}
    )


