from typing import List

from typing import List

CRISIS_KEYWORDS: List[str] = [
    "suicidal",
    "kill myself",
    "want to die",
    "ending it all",
    "can't go on",
    "no reason to live",
    "self-harm",
    "cutting",
    "jump off",
    "overdose",
    "hurting myself",
    "take my life",
    "give up",
    "die",
    "not safe",
    "hate myself",
    "life is pointless",
    "I'm done",
    "end my life",
    "drowning",
    "slit my wrist",
]
SAFETY_MESSAGE = {
    "text": (
        "I'm really sorry you're feeling this way. You're not alone, and there are people who care about you. "
        "Please consider reaching out to a mental health professional or a crisis line in your area.\n\n"
        "**If you're in immediate danger, please contact emergency services.**\n\n"
        "- **USA:** 988 Suicide & Crisis Lifeline\n"
        "- **UK:** Samaritans at 116 123\n"
        "- **Canada:** Talk Suicide Canada: 1-833-456-4566\n"
        "- **India:** iCall: +91 9152987821\n\n"
        "Would you like help finding more resources?"
    ),
    "urgent": True,
    "escalate": True,
}


def contains_crisis_keywords(text: str) -> bool:
    lowered = text.lower()
    return any(keyword in lowered for keyword in CRISIS_KEYWORDS)
