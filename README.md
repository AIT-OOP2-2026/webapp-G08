# アプリ名: 図書貸出管理アプリ

概要:
図書館の本と会員を登録し、どの会員がどの本をいつ借りたかを管理するアプリです。

## メンバーと担当

| 学籍番号 | 担当 |
|---|---|
| K25132 | リーダー（README・レビュー・マージ） |
| K25087 | 本（Book） |
| K25058 | 会員（Member） |
| K25113 | 貸出（Loan） |

## データ設計

- 本（Book）: title 文字 / author 文字 / genre 文字 / pages 整数 / published_year 整数
- 会員（Member）: name 文字 / grade 整数 / joined_date 日付
- 貸出（Loan）: member 会員 / book 本 / loan_date 日付 / due_date 日付

## アピールポイント

この部分に、発表に替わる内容を書きます。
アプリケーション動作のサンプル動画などを貼り付けられると良いです。
※動画の貼り付けは、GIFアニメーションなどでも可です。

## 動作条件: require

> 動作に必要な条件を書いてください。

```bash
python 3.14 or higher

# python lib
Flask==3.1.3
peewee==4.5.3
```

## 使い方: usage

> このリポジトリのアプリを動作させるために行う手順を詳細に書いてください。

```bash
$ python app.py
# Try accessing "http://localhost:8080" in your browser.
```
