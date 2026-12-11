from peewee import SqliteDatabase
from .db import db
from .user import User
from .book import Book  # Book に変更
from .order import Order
from .loan import Loan

# モデルのリストを定義しておくと、後でまとめて登録しやすくなります
MODELS = [
    User,
    Book,  # Book に変更
    Order,
    Loan
]

# データベースの初期化関数
def initialize_database():
    db.connect()
    db.create_tables(MODELS, safe=True)
    db.close()