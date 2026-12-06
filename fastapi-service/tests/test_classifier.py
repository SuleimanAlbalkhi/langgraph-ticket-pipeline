"""Unit-Tests für das Self-Consistency-Mehrheitsvotum (mit N_VOTES=3 getestet,
damit die Mehrheitslogik abgesichert bleibt, auch wenn produktiv 1 Lauf genügt)."""
import pytest

from app.graph.nodes import classifier
from app.graph.nodes.classifier import _majority_vote


@pytest.fixture(autouse=True)
def three_votes(monkeypatch):
    monkeypatch.setattr(classifier, "N_VOTES", 3)


def test_unanimous_vote():
    votes = [("billing_dispute", "high")] * 3
    assert _majority_vote(votes) == ("billing_dispute", "high")


def test_two_of_three_wins_independently_per_field():
    # category und urgency werden unabhängig voneinander per Mehrheit bestimmt.
    votes = [("billing_dispute", "high"), ("billing_dispute", "medium"), ("general_inquiry", "medium")]
    assert _majority_vote(votes) == ("billing_dispute", "medium")


def test_failed_runs_leave_remaining_vote():
    # Nur 1 von 3 Läufen erfolgreich: der verbleibende Lauf entscheidet.
    assert _majority_vote([("technical_support", "low")]) == ("technical_support", "low")


def test_single_vote(monkeypatch):
    monkeypatch.setattr(classifier, "N_VOTES", 1)
    assert _majority_vote([("general_inquiry", "low")]) == ("general_inquiry", "low")
