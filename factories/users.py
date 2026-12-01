from uuid import uuid4

def create_user():
    return {"email": f"qa-{uuid4().hex}@example.test", "name": "Demo User"}
