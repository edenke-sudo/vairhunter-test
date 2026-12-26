"""Unrelated functions, so the list has something to rank below the match."""
import json


def total_price(items):
    return sum(item["price"] * item["count"] for item in items)


def parse_settings(text):
    data = json.loads(text)
    return {key.lower(): value for key, value in data.items()}


def greeting(user):
    return "Hello, " + user.get("name", "guest")
