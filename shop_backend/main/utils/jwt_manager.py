import jwt
import datetime
import os
from dotenv import load_dotenv

load_dotenv()

JWT_SECRET = os.getenv("JWT_SECRET_KEY")          # use env var in production
JWT_ALGORITHM = "HS256"
JWT_ACCESS_TOKEN_LIFETIME = datetime.timedelta(minutes=30)
JWT_REFRESH_TOKEN_LIFETIME = datetime.timedelta(days=7)


def generate_access_token(user_id):
    expiration = datetime.datetime.utcnow() + JWT_ACCESS_TOKEN_LIFETIME
    token = jwt.encode(
        {"user_id": user_id, "exp": expiration},
        JWT_SECRET,
        algorithm=JWT_ALGORITHM,
    )
    return token


def generate_refresh_token(user_id):
    expiration = datetime.datetime.utcnow() + JWT_REFRESH_TOKEN_LIFETIME
    token = jwt.encode(
        {"user_id": user_id, "exp": expiration, "type": "refresh"},
        JWT_SECRET,
        algorithm=JWT_ALGORITHM,
    )
    return token

