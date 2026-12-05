from pydantic import BaseModel, ValidationError

class User(BaseModel):
    id: int
    name: str
    is_active: bool = True

user = User(id="101", name="Sonal")
print(user. id)
print(user.is_active)

try:
    User(id="abc", name="Neha")
except ValidationError as e:
    print(e)