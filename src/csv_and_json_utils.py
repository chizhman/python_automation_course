import csv
import json
from pathlib import Path
from typing import Union

BASE_DIR = Path(__file__).resolve().parent.parent

def read_json(file_name) -> Union[dict, list]:
    file_path = BASE_DIR / "data" / file_name
    with open(file_path) as json_file:
        data = json.load(json_file)
    return data

def write_json(file_name, data: Union[list, dict]) -> None:
    file_path = BASE_DIR / "data" / file_name
    with open(file_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

def read_csv(file_name) -> list[dict]:
    file_path = BASE_DIR / "data" / file_name
    with open(file_path) as csv_file:
        data = list(csv.DictReader(csv_file))
    return data

def book_groups(books, users):
    books_count = len(books)
    users_count = len(users)

    main_portion = books_count // users_count
    last_portion = books_count % users_count

    groups = []
    start = 0
    for i in range(books_count):
        count = main_portion + 1 if i < last_portion else main_portion
        groups.append(books[start:start + count])
        start += count
    return groups


if __name__ == "__main__":
    users = read_json("users.json")
    books = read_csv("books.csv")
    books_groups = book_groups(books, users)

    for user, user_books in zip(users, books_groups):
        user["books"] = user_books

    write_json("UsersWithBooks.json", users)
