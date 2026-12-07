from pathlib import Path

import pytest

from build.compute import compute_bestiary


@pytest.fixture
def bestiary_dir():
    p = Path(".claude/ext/5etools-src/data/bestiary")
    if not p.exists():
        pytest.skip("5etools data not present")
    return p


def test_bestiary_tip_facts(bestiary_dir):
    party = {"members": [
        {"id": "a", "name": "Aa", "image": "a.png", "kills": [
            {"creature": "Zombie", "date": "2026-05-03", "method": "Fireball"},
            {"creature": "Zombie", "date": "2026-04-01", "method": "Fireball"}]},
        {"id": "b", "name": "Bb", "image": "b.png", "kills": [
            {"creature": "Zombie", "date": "2026-06-01", "method": "Longbow"}]},
    ]}
    tip = compute_bestiary(party)[0]["creatures"][0]["tip"]
    assert [(s["name"], s["count"]) for s in tip["slayers"]] == [("Aa", 2), ("Bb", 1)]
    assert (tip["first"], tip["last"]) == ("01 APR 2026", "01 JUN 2026")
    assert (tip["method"], tip["method_n"]) == ("Fireball", 2)
    assert tip["xp"] > 0 and tip["cr"]
