"""Interludes: hand-authored side accounts printed between Chronicle sessions."""
from build.compute import compute_chronicle, compute_landing_interlude
from build.validators import validate_interludes

LOG = {"entries": [
    {"session": 1, "date": "2026-01-01", "iu_day": 1, "iu_month": "Nightal"},
    {"session": 2, "date": "2026-01-08", "iu_day": 5, "iu_month": "Nightal"},
]}


def _interlude(**over):
    base = {
        "id": "north",
        "after_session": 1,
        "title": "A Side Trip",
        "iu_span": "2–4 Nightal",
        "preface": "Not mine.\n\nV.G.",
        "prologue": ["It began."],
        "days": [{"day": "2 Nightal", "title": "Rain", "paragraphs": ["It rained."]}],
    }
    base.update(over)
    return base


def test_valid_interlude_passes():
    assert validate_interludes(LOG, [_interlude()]) == []


def test_no_interludes_is_fine():
    assert validate_interludes(LOG, []) == []


def test_unknown_after_session_is_orphan():
    errors = validate_interludes(LOG, [_interlude(after_session=9)])
    assert [e.kind for e in errors] == ["ORPHAN"]


def test_blank_required_field_is_malformed():
    errors = validate_interludes(LOG, [_interlude(preface="  ")])
    assert [(e.kind, e.field) for e in errors] == [("MALFORMED", "preface")]


def test_empty_days_is_malformed():
    errors = validate_interludes(LOG, [_interlude(days=[])])
    assert [(e.kind, e.field) for e in errors] == [("MALFORMED", "days")]


def test_day_without_paragraphs_is_malformed():
    errors = validate_interludes(
        LOG, [_interlude(days=[{"day": "2 Nightal", "title": "Rain", "paragraphs": []}])])
    assert [(e.kind, e.field) for e in errors] == [("MALFORMED", "days[0].paragraphs")]


def test_duplicate_id_is_malformed():
    errors = validate_interludes(LOG, [_interlude(), _interlude(after_session=2)])
    assert [(e.kind, e.field) for e in errors] == [("MALFORMED", "id")]


def test_chronicle_attaches_interlude_after_its_session():
    chron = compute_chronicle(LOG, [], [], {"members": []}, [_interlude()])
    s1, s2 = chron["chapters"][0]["sessions"]
    assert [i["title"] for i in s1["interludes"]] == ["A Side Trip"]
    assert s2["interludes"] == []


def test_chronicle_without_interludes_arg_still_works():
    chron = compute_chronicle(LOG, [], [], {"members": []})
    assert all(s["interludes"] == [] for s in chron["chapters"][0]["sessions"])


def _chron(n_sessions, interludes):
    log = {"entries": [{"session": i, "date": f"2026-01-{i:02d}", "iu_day": i, "iu_month": "Nightal"}
                       for i in range(1, n_sessions + 1)]}
    return compute_chronicle(log, [], [], {"members": []}, interludes)


def test_landing_interlude_shows_recent_one():
    chron = _chron(5, [_interlude(after_session=5)])
    li = compute_landing_interlude(chron)
    assert li["id"] == "north"
    assert li["after_label"] == "V"
    assert li["lede"] == "Not mine."      # first paragraph of the preface only


def test_landing_interlude_lingers_for_three_sessions_then_drops():
    assert compute_landing_interlude(_chron(7, [_interlude(after_session=5)])) is not None
    assert compute_landing_interlude(_chron(8, [_interlude(after_session=5)])) is None


def test_landing_interlude_picks_the_newest():
    chron = _chron(5, [_interlude(after_session=4, id="old"), _interlude(after_session=5, id="new")])
    assert compute_landing_interlude(chron)["id"] == "new"


def test_landing_interlude_none_without_interludes():
    assert compute_landing_interlude(_chron(3, [])) is None
