from passlib.context import CryptContext
from jose import jwt
from datetime import datetime, timedelta
from models.database import users_collection

SECRET_KEY = "mysecretkey"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60

pwd_context = CryptContext(schemes=["argon2"], deprecated="auto")

def hash_password(password: str):
    return pwd_context.hash(password)

def verify_password(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)

def register_user(name, phone, password):
    if users_collection.find_one({"$or": [{"name": name}, {"phone": phone}]}):
        return None

    users_collection.insert_one({
        "name": name,
        "phone": phone,
        "password": hash_password(password)
    })
    return True

def authenticate_user(identifier, password):
    user = users_collection.find_one({
        "$or": [{"name": identifier}, {"phone": identifier}]
    })

    if not user or not verify_password(password, user["password"]):
        return None

    return create_access_token({"sub": user["name"]})

def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
