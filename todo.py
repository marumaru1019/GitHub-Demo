#!/usr/bin/env python3
"""シンプルなTodo管理CLIツール"""

import argparse
import json
import os
from datetime import datetime

# todo.jsonのパス（スクリプトと同じディレクトリに保存）
TODO_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "todo.json")


def load_todos():
    """todo.jsonからタスクを読み込む"""
    if not os.path.exists(TODO_FILE):
        return []
    with open(TODO_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_todos(todos):
    """タスクをtodo.jsonに保存する"""
    with open(TODO_FILE, "w", encoding="utf-8") as f:
        json.dump(todos, f, ensure_ascii=False, indent=2)


def get_next_id(todos):
    """次のIDを取得する（連番）"""
    if not todos:
        return 1
    return max(todo["id"] for todo in todos) + 1


def add_todo(task):
    """タスクを追加する"""
    todos = load_todos()
    new_todo = {
        "id": get_next_id(todos),
        "task": task,
        "done": False,
        "created_at": datetime.now().isoformat()
    }
    todos.append(new_todo)
    save_todos(todos)
    print(f"タスクを追加しました: [{new_todo['id']}] {task}")


def list_todos():
    """タスク一覧を表示する"""
    todos = load_todos()
    if not todos:
        print("タスクはありません。")
        return
    
    print("=== Todo一覧 ===")
    for todo in todos:
        status = "✓" if todo["done"] else " "
        print(f"[{status}] {todo['id']}: {todo['task']}")


def done_todo(todo_id):
    """タスクを完了にする"""
    todos = load_todos()
    for todo in todos:
        if todo["id"] == todo_id:
            todo["done"] = True
            save_todos(todos)
            print(f"タスクを完了にしました: [{todo_id}] {todo['task']}")
            return
    print(f"ID {todo_id} のタスクが見つかりません。")


def delete_todo(todo_id):
    """タスクを削除する"""
    todos = load_todos()
    for i, todo in enumerate(todos):
        if todo["id"] == todo_id:
            deleted = todos.pop(i)
            save_todos(todos)
            print(f"タスクを削除しました: [{todo_id}] {deleted['task']}")
            return
    print(f"ID {todo_id} のタスクが見つかりません。")


def main():
    parser = argparse.ArgumentParser(description="シンプルなTodo管理CLIツール")
    subparsers = parser.add_subparsers(dest="command", help="利用可能なコマンド")

    # addコマンド
    add_parser = subparsers.add_parser("add", help="タスクを追加")
    add_parser.add_argument("task", type=str, help="追加するタスクの内容")

    # listコマンド
    subparsers.add_parser("list", help="タスク一覧を表示")

    # doneコマンド
    done_parser = subparsers.add_parser("done", help="タスクを完了にする")
    done_parser.add_argument("id", type=int, help="完了にするタスクのID")

    # deleteコマンド
    delete_parser = subparsers.add_parser("delete", help="タスクを削除")
    delete_parser.add_argument("id", type=int, help="削除するタスクのID")

    args = parser.parse_args()

    if args.command == "add":
        add_todo(args.task)
    elif args.command == "list":
        list_todos()
    elif args.command == "done":
        done_todo(args.id)
    elif args.command == "delete":
        delete_todo(args.id)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
