from fastapi import FastAPI, Header, HTTPException
from .auth import validate_token

app = FastAPI(title="Internal Platform")

@app.get("/api/v1/health")
def health():
    return {"status": "ok", "service": "internal-platform"}

@app.get("/api/v1/users/{user_id}/permissions")
def get_permissions(user_id: str, authorization: str = Header(...)):
    token = authorization.removeprefix("Bearer ")
    if not validate_token(token):
        raise HTTPException(status_code=401, detail="Invalid token")
    return {"user_id": user_id, "permissions": ["read:data", "write:reports"]}
