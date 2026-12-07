from build.compute import compute_ascent, _ASCENT_LVL_GAP


def test_ascent_level_labels_never_collide():
    # 14,000 XP puts the party at level 6; thresholds II and III sit within a
    # few units of IV on the linear axis and must lose their labels.
    log = {"entries": [{"date": "2026-01-01", "title": "x", "type": "combat",
                        "perPc": 14000, "totalXp": 14000, "shares": ["a"]}]}
    th = compute_ascent(log)["thresholds"]
    ys = [t["y"] for t in th if t["labelled"]]
    assert all(b - a >= _ASCENT_LVL_GAP for a, b in zip(sorted(ys), sorted(ys)[1:]))
    assert th[-1]["labelled"]                      # the next level is always named
    assert not all(t["labelled"] for t in th)      # something was dropped


def test_ascent_level_labels_cut_off_cleanly():
    # No labelled threshold below an unlabelled one.
    log = {"entries": [{"date": "2026-01-01", "title": "x", "type": "combat",
                        "perPc": 14000, "totalXp": 14000, "shares": ["a"]}]}
    flags = [t["labelled"] for t in compute_ascent(log)["thresholds"]]
    assert flags == sorted(flags)
