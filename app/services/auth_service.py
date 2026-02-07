from app.models.user import users

def login(email: str, password: str):
    for user in users:
        if user["email"] == email and user["password"] == password:
            return {"token": "token1234", "role": user["role"]}
    return None

