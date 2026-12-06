
import json
from pathlib import Path

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "sample_conversations.json"


def load_sample_conversations():
    """Load demo conversations from the JSON file."""
    with open(DATA_PATH, "r", encoding="utf-8") as file:
        conversations = json.load(file)

    return conversations


def get_demo_conversation(conversation_id):
    """Get one demo conversation using its ID."""
    conversations = load_sample_conversations()

    for conversation in conversations:
        if conversation["id"] == conversation_id:
            return conversation

    return None
