from peewee import IntegerField
from db.database import BaseModel


class User(BaseModel):
    user_id = IntegerField(unique=True)

    class Meta:
        table_name = "users"
