"""Valuebet-Challenge: eigener Telegram-Kanal, getrennt vom übrigen Versand.

Zielkanal steht in challenge/channel.txt: @name oder das Wort TELEGRAM_CHAT_ID für das
gleichnamige Secret. Ohne Eintrag wird nichts gesendet.
  python -m oddswatch.challenge check    prüft Bot und Rechte, sendet nichts
  python -m oddswatch.challenge publish  sendet challenge/reports/telegram_outbox/*.json
"""
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

from .telegram import send
from .telegram_outbox import publish

ROOT = Path("challenge")


def channel(root=ROOT):
    value = (root / "channel.txt").read_text(encoding="utf-8").strip()
    # "TELEGRAM_CHAT_ID" = Kanal aus dem gleichnamigen Secret verwenden
    return os.environ.get(value, "") if value == "TELEGRAM_CHAT_ID" else value


def api(method, **params):
    token = os.environ["TELEGRAM_BOT_TOKEN"]
    url = f"https://api.telegram.org/bot{token}/{method}"
    try:
        with urllib.request.urlopen(url, urllib.parse.urlencode(params).encode(), timeout=20) as r:
            return json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        return json.loads(e.read().decode())


def find(title="Gewinne mit Sportwetten"):
    """Sucht den Kanal in TELEGRAM_CHAT_ID und in den letzten Bot-Updates (nur lesen)."""
    chats = []
    if os.environ.get("TELEGRAM_CHAT_ID"):
        cur = api("getChat", chat_id=os.environ["TELEGRAM_CHAT_ID"]).get("result") or {}
        same = (cur.get("title") or "").strip().lower() == title.lower()
        print(f"TELEGRAM_CHAT_ID: {cur.get('type')}, " + ("ist" if same else "ist nicht") + f" {title}")
        chats.append(cur)
    for upd in api("getUpdates").get("result") or []:
        for value in upd.values():
            if isinstance(value, dict) and "chat" in value:
                chats.append(value["chat"])
    hits = {(c.get("type"), c.get("username")) for c in chats
            if (c.get("title") or "").strip().lower() == title.lower()}
    for kind, name in hits:
        print(f"Gefunden: {title} ({kind}), " + (f"@{name}" if name else "kein öffentlicher Name"))
    if not hits:
        print(f"{title}: nicht gefunden")


def check():
    me = api("getMe")
    if not me.get("ok"):
        raise SystemExit(f"Bot-Token ungültig: {me.get('description')}")
    bot = me["result"]
    print(f"Bot: @{bot['username']} ({bot['first_name']})")
    target = channel()
    if not target:
        print("Kanal: noch nicht eingetragen")
        find()
        return
    chat = api("getChat", chat_id=target)
    if not chat.get("ok"):
        raise SystemExit(f"Kanal {target}: {chat.get('description')}")
    if chat["result"].get("type") != "channel":
        raise SystemExit("Ziel ist kein Kanal")
    print(f"Kanal: {chat['result'].get('title')} ({chat['result'].get('type')})")
    member = api("getChatMember", chat_id=target, user_id=bot["id"])
    info = member.get("result") or {}
    if info.get("status") != "administrator" or not info.get("can_post_messages"):
        raise SystemExit(f"Bot darf nicht posten: {info.get('status') or member.get('description')}")
    print("Bot ist Administrator und darf posten")


def run_publish(root=ROOT, sender=send, now=None):
    target = channel(root)
    if not target:
        raise SystemExit("challenge/channel.txt ist leer, nichts gesendet")
    publish(root, lambda text: sender(text, chat_id=target), now)


if __name__ == "__main__":
    {"check": check, "publish": run_publish}[sys.argv[1]]()
