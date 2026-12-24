import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from triage import triage
from alert_triage import score_alert
from evals import run_evals


def test_password_ticket():
    t = triage("Account locked, password reset urgent")
    assert t.category == "password" and t.priority == "P1"


def test_network_ticket():
    assert triage("VPN not connecting").route == "network-team"


def test_unknown_is_general_low_confidence():
    t = triage("Something feels slow")
    assert t.category == "general" and t.confidence < 0.5


def test_critical_alert_human_review():
    a = score_alert("Ransomware note + malware detected")
    assert a["level"] == "critical" and a["action"] == "human-review-now"


def test_benign_alert_logged():
    assert score_alert("User opened Word")["action"] == "log-and-watch"


def test_all_evals_pass():
    r = run_evals()
    assert r["passed"] == r["total"] and r["total"] >= 5
