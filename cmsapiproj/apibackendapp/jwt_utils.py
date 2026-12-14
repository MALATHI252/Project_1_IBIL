import json
import base64
import hmac
import hashlib
import time
import uuid
from django.conf import settings
def base64url_encode(data):
    encoded = base64.urlsafe_b64encode(data)
    encoded = encoded.rstrip(b'=')
    return encoded.decode('ascii')
def base64url_decode(data):
    padding='='*(-len(data)%4)
    decoded=base64.urlsafe_b64decode(data+padding)
    return decoded
def create_header():
    header={
        "alg":"HS256",
        "typ":"JWT"
    }
    header_json=json.dumps(header).encode("utf-8")
    encoded_header=base64url_encode(header_json)
    return encoded_header
def create_payload(user_id,username,token_type,expiry_seconds):
    current_time=int(time.time())
    payload={
        "user_id":user_id,
        "username":username,
        "token_type":token_type,
        "jti":str(uuid.uuid4()),
        "iat":current_time,
        "exp":current_time+expiry_seconds
    }
    payload_json=json.dumps(payload).encode("utf-8")
    encoded_payload=base64url_encode(payload_json)
    return encoded_payload
def create_signature(encoded_header,encoded_payload):
    message=encoded_header+"."+encoded_payload
    secret_key=settings.JWT_SECRET_KEY.encode("utf-8")
    signature=hmac.new(secret_key,
                       message.encode("utf-8"),
                       hashlib.sha256).digest()
    encoded_signature=base64url_encode(signature)
    return encoded_signature

def verify_signature(encoded_header, encoded_payload, received_signature):

    expected_signature = create_signature(
        encoded_header,
        encoded_payload
    )

    return hmac.compare_digest(
        expected_signature,
        received_signature
    )
def create_token(user_id,username,token_type,expiry_seconds):
    encoded_header=create_header()
    encoded_payload=create_payload(
        user_id,username,token_type,expiry_seconds
    )
    signature=create_signature(encoded_header,encoded_payload)
    token=(encoded_header+"."+encoded_payload+"."+signature)
    return token
def decode_header(encoded_header):
    header_bytes=base64url_decode(encoded_header)
    header_json=header_bytes.decode("utf-8")
    header=json.loads(header_json)
    return header
def decode_payload(encoded_payload):
    payload_bytes=base64url_decode(encoded_payload)
    payload_json=payload_bytes.decode("utf-8")
    payload=json.loads(payload_json)
    return payload
def validate_token(token):
    parts=token.split(".")
    if len(parts)!=3:
        raise ValueError("Invalid token structure")
    encoded_header=parts[0]
    encoded_payload=parts[1]
    received_signature=parts[2]
    if not verify_signature(
        encoded_header,encoded_payload,received_signature
    ):
        raise ValueError("invalid token signature")
    header=decode_header(encoded_header)
    payload=decode_payload(encoded_payload)
    if header.get("alg")!="HS256":
        raise ValueError("Invalid algorithm")
    if header.get("typ")!="JWT":
        raise ValueError("Invalid token type")
    
    current_time=int(time.time())
    expiry_time=payload.get("exp")
    if not isinstance(expiry_time,int):
        raise ValueError("invalid expiry time")
    if current_time>=expiry_time:
        raise ValueError("Token has expired")
    
    user_id=payload.get("user_id")
    if type(user_id) is not int or user_id <= 0:
        raise ValueError("Invalid user ID")
    username = payload.get("username")
    if not isinstance(username, str) or not username.strip():
        raise ValueError("Invalid username")
    token_type = payload.get("token_type")
    
    if token_type not in ["access", "refresh"]:
        raise ValueError("Invalid token type")
    jti = payload.get("jti")
    if not isinstance(jti, str) or not jti:
        raise ValueError("Invalid token ID")
    issued_at = payload.get("iat")
    if type(issued_at) is not int:
        raise ValueError("Invalid issued-at time")
    if issued_at > current_time:
        raise ValueError("Token issued in the future")

    if issued_at >= expiry_time:
        raise ValueError("Invalid token time range")
    return payload
def create_token_pair(user):
    access_token=create_token(user.id,user.username,"access",settings.ACCESS_TOKEN_EXPIRY)
    refresh_token=create_token(user.id,user.username,"refresh",settings.REFRESH_TOKEN_EXPIRY)
    return{
        "access_token":access_token,
        "refresh_token":refresh_token
    }