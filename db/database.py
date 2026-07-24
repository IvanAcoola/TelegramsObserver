from peewee import Model, SqliteDatabase

db = SqliteDatabase("botdata.db")


class BaseModel(Model):
    class Meta:
        database = db
