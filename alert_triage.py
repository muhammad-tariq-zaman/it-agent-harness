"""Defensive alert triage (MVP). a16z 2027: 'Trust Under Fire'.

Scores log lines so humans only see high-risk alerts. Defensive only:
no offensive actions, no auto-blocking — a human decides.
"""
RISK = {
    "failed login": 30, "brute": 50, "ransom": 90, "malware": 80,
    "phishing": 70, "port scan": 40, "unusual location": 35,
    "privilege escalation": 85, "honeypot": 60, "decoy": 60,
}


def score_alert(line: str) -> dict:
    low = line.lower()
    hits = [k for k in RISK if k in low]
    score = min(100, sum(RISK[k] for k in hits))
    level = "critical" if score >= 80 else "high" if score >= 50 else \
        "medium" if score >= 30 else "low"
    return {"line": line, "score": score, "level": level, "signals": hits,
            "action": "human-review-now" if score >= 50 else "log-and-watch"}
