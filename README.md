# IT Agent Harness — a16z Big Ideas 2027 MVP

Built 23 Dec 2026 from a16z's 2027 themes, matched to Muhammad Tariq Zaman's
IT-support background. Free, rule-based, no paid API.

- **The Company That Learns:** `triage.py` routes IT tickets;
  `evals.py` turns every failure into a permanent eval case
  (`record_failure`) — simulate → test → measure loop.
- **Trust Under Fire:** `alert_triage.py` scores defensive security
  alerts; humans only review high-risk. No auto-blocking, no offensive use.

Run: `python3 evals.py` · Tests: `python3 -m pytest tests/ -q`

Status: local prototype, not published. Next (on approval): GitHub repo,
Fiverr gig draft, blog post. Not a production security product.
