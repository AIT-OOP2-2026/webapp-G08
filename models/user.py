from peewee import Model, CharField
from .db import db

class User(Model):
    name = CharField()
    member_id = CharField()

    class Meta:
        database = db