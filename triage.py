"""IT ticket triage agent (rule-based MVP, no paid API).

a16z 2027 idea: 'The Company That Learns' — self-improving harness.
Every failure becomes a live eval case (see evals.py).
"""
from dataclasses import dataclass

CATEGORIES = {
    "password": ["password", "locked out", "account locked", "reset"],
    "network": ["wifi", "wi-fi", "internet", "vpn", "lan", "network"],
    "email": ["outlook", "email", "mailbox", "m365", "microsoft 365"],
    "hardware": ["printer", "laptop", "monitor", "keyboard", "mouse"],
    "access": ["permission", "access denied", "shared folder", "active directory"],
}
URGENT = ["urgent", "down", "cannot work", "deadline", "exam", "patient"]


@dataclass
class Ticket:
    text: str
    category: str
    priority: str
    route: str
    confidence: float


def triage(text: str) -> Ticket:
    low = text.lower()
    scores = {c: sum(k in low for k in keys) for c, keys in CATEGORIES.items()}
    best = max(scores, key=scores.get)
    hits = scores[best]
    category = best if hits else "general"
    confidence = min(0.95, 0.4 + 0.25 * hits) if hits else 0.3
    priority = "P1" if any(u in low for u in URGENT) else ("P2" if hits else "P3")
    route = {
        "password": "identity-team", "network": "network-team",
        "email": "m365-admin", "hardware": "desktop-support",
        "access": "identity-team", "general": "helpdesk",
    }[category]
    return Ticket(text, category, priority, route, round(confidence, 2))
