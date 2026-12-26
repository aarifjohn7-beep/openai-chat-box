import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app import ai_reply, demo_reply


def test_demo_reply_mentions_question():
    assert "What is AI?" in demo_reply("What is AI?")


def test_ai_reply_without_key_uses_demo_mode():
    reply = ai_reply([{"role": "user", "content": "Hello"}], api_key="")
    assert "Demo mode" in reply
