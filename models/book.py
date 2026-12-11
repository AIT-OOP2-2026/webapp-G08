from peewee import Model, CharField
from .db import db


class Book(Model):
    title = CharField()  # 本のタイトル（元の name）
    genre = CharField()  # ジャンル（元の price の代わり）

    class Meta:
        database = db