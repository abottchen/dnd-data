# Running Tally and Reliquary Graveyard Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Replace the per-session kill bars with a fixed-size running-tally chart, and the Reliquary list with a token graveyard and headstone panel.

**Architecture:** Both are render-layer changes. `build/compute.py` reshapes two context values; two Jinja partials, `_script.html` and `site/styles.css` draw them. Nothing in `data/`, `build/authored/`, prompts or the orchestrator changes.

**Tech Stack:** Python 3 + Jinja2, plain CSS, inline vanilla JS, pytest.

**Spec:** `docs/superpowers/specs/2026-12-26-tally-and-graveyard-design.md`

## Global Constraints

- Site keeps its 1200px minimum width; no phone layout.
- Use existing palette tokens (`--brass`, `--brass-hi`, `--paper`, `--paper-dim`, `--rule`, `--rule-strong`, `--seal`, `--ink-soft`, `--ink-deep`) and typefaces. One new token: `--brass-low: #6b5130` (tally base).
- Verse and annotation are trusted HTML; everything else is escaped.
- Visible keyboard focus on every new interactive element; no new motion.
- No commits: leave the work uncommitted on a new branch `site/tally-and-graveyard` for the user to review.
- No real player names anywhere (member ids in `data/party.json` may contain them; never copy ids into docs, tests or commit text).

## Review Focus

- A character with zero kills: chart shows flat empty columns and no cap; Reliquary shows `.reliquary-empty` and no headstone. (Task 1 and Task 2 tests.)
- A kill whose date is not in the session log: it still appears, filed under the chapter of the nearest earlier session. (Task 2 test.)
- A creature with no token: placeholder pip in graveyard and headstone, no broken image. (Task 2 test + Task 3 visual check.)
- Verse or annotation containing `"` or `&middot;`: survives the data attribute round trip intact. (Task 3 visual check on a real `&middot;` annotation.)
- Hovering the empty air above a short column still opens its tooltip. (Task 3 visual check.)

---

### Task 1: Running tally chart

**Files:**
- Modify: `build/compute.py` (`compute_sessions_chart`, about lines 220–288)
- Modify: `build/templates/_trials.html` (the `.sessions` block)
- Modify: `build/templates/_script.html` (the "Sessions Chart" IIFE)
- Modify: `site/styles.css` (the "Sessions chart" section; add `--brass-low` to `:root`)
- Test: `tests/test_compute.py`

**Interfaces:**
- Produces: `compute_sessions_chart(party) -> {"sessions", "months", "per_char", "top", "ticks"}`. Each bar in `per_char[id]`: `date`, `date_label`, `count`, `zero`, `kills` (unchanged), plus `before` (int), `after` (int), `base_pct` (float, `before/top*100`), `cap_pct` (float, `count/top*100`), `is_last` (bool). `ticks`: `[{"value": int, "pct": float}]`. `height_pct`, `party_max`, `scale` are removed.

- [ ] **Step 1: Replace `test_sessions_chart_uses_party_max_for_scaling` with failing tests**

```python
def _tally_party():
    k = lambda d: {"date": d, "creature": "x", "method": "m"}
    return {"members": [
        {"id": "a", "kills": [k("2026-04-01"), k("2026-04-23"), k("2026-04-23"), k("2026-04-23")]},
        {"id": "b", "kills": [k("2026-04-01")]},
        {"id": "c", "kills": []},
    ]}

def test_sessions_chart_running_tally():
    r = compute_sessions_chart(_tally_party())
    a = r["per_char"]["a"]
    assert [(b["before"], b["count"], b["after"]) for b in a] == [(0, 1, 1), (1, 3, 4)]
    assert [b["is_last"] for b in a] == [False, True]
    b2 = r["per_char"]["b"][1]
    assert (b2["before"], b2["count"], b2["after"], b2["zero"]) == (1, 0, 1, True)

def test_sessions_chart_shares_one_scale_across_party():
    r = compute_sessions_chart(_tally_party())
    assert r["top"] == 20                      # largest total 4, step 20
    assert r["ticks"] == [{"value": 20, "pct": 100.0}]
    assert r["per_char"]["a"][1]["base_pct"] == 5.0
    assert r["per_char"]["a"][1]["cap_pct"] == 15.0

def test_sessions_chart_zero_kill_member_and_empty_party():
    r = compute_sessions_chart(_tally_party())
    assert all(b["after"] == 0 and b["zero"] for b in r["per_char"]["c"])
    empty = compute_sessions_chart({"members": []})
    assert empty["per_char"] == {} and empty["top"] == 20

def test_sessions_chart_tick_step_grows_with_totals():
    k = {"date": "2026-04-01", "creature": "x", "method": "m"}
    r = compute_sessions_chart({"members": [{"id": "a", "kills": [k] * 100}]})
    assert r["top"] == 120 and [t["value"] for t in r["ticks"]] == [40, 80, 120]
```

- [ ] **Step 2: Run** `.venv/bin/pytest tests/test_compute.py -k sessions_chart -v` — expect the four new tests to FAIL.

- [ ] **Step 3: Rework `compute_sessions_chart`.** Keep `all_dates`, `months` and the per-date kill lists. `party_total = max member kill count (0 if none)`; `step = 20 if party_total <= 80 else 40 if party_total <= 160 else 50`; `top = max(step, ceil((party_total + 1) / step) * step)`; ticks at every `step` up to `top`. Per member, walk dates accumulating `before`/`after`.

- [ ] **Step 4: Run the same pytest command** — expect PASS. `test_sessions_chart_labels_anchor_months_not_sessions` must still pass untouched.

- [ ] **Step 5: Rewrite the `.sessions` block in `_trials.html`.** Structure:

```
.sessions
  sub_head("Across the Ages")
  .tally
    .tally-axis      one <span style="bottom: pct%"> per tick
    .tally-plot      one .tally-grid line per tick, then
      .tally-cols    one <button class="tally-col"> per bar
                       data-kills, data-date, data-after; aria-label "DATE, N fallen, tally M"
                       .tally-total (only when is_last; text = after)
                       .tally-cap  style="height: cap_pct%"  (omitted when zero)
                       .tally-base style="height: base_pct%"
    .tally-months    one .month-label per month, style="flex: n 1 0%"
```

- [ ] **Step 6: Replace the "Sessions chart" CSS section.** Fixed values: plot height 240px; `.tally-cols` is `display:flex; gap:2px` filling the plot; `.tally-col` is `flex: 1 1 0; min-width: 0; height: 100%` with `display:flex; flex-direction:column; justify-content:flex-end`, no background or border, `cursor: help`. The button itself is the full plot height, which is what makes the whole vertical band the hover target. Cap `--brass-hi`, base `--brass-low`. On `.tally-col:hover` and `:focus-visible`: cap and base brighten and the column gets a faint `rgba(184,137,74,0.08)` background so the band reads as active. Gridlines `1px solid rgba(184,137,74,0.14)`; axis labels and month labels reuse the existing 10px IBM Plex label style. Delete the old `.session-bar`, `.bar-stack`, `.bar`, `.bar-count` and `.session-month` rules.

- [ ] **Step 7: Update the tooltip IIFE in `_script.html`.** Select `.tally-col`; listen for `mouseenter`/`mouseleave` and `focus`/`blur`; keep today's HTML (count, "N fallen · date", per-kill list with token, creature, method); append `<div class="tip-total">Tally after this session: N</div>` from `data-after`. Anchor `Tip.show` to the column's `.tally-cap`, or `.tally-base`, or the column itself, whichever exists first with non-zero height.

### Task 2: Reliquary data and markup

**Files:**
- Modify: `build/compute.py` (`compute_reliquary` and its call site in `compute_all`, about line 1371)
- Modify: `build/templates/_reliquary.html`
- Modify: `site/styles.css` (the "Reliquary" section)
- Test: `tests/test_compute.py`

**Interfaces:**
- Produces: `compute_reliquary(party, authored_kills, session_log=None, chapters_authored=None) -> dict[str, list[dict]]`. Each row keeps `date`, `date_label`, `creature`, `cr_label`, `verse`, `annotation`, and gains `token_url` (str or None, resolved like the chart's: `CUSTOM_CREATURE_TOKENS` then `bestiary_lookup`), `chapter` (title str, or None when no chapter data), `new_chapter` (bool, first row of its chapter), `new_session` (bool, date differs from previous row; False on a chapter's first row), `index` (0-based position in the member's list).
- Consumed by Task 3: each token is `<button class="stone" data-i data-creature data-verse data-note data-when data-token>`; the headstone is `.headstone` containing `.headstone-token`, `.headstone-creature`, `.headstone-verse`, `.headstone-note`, `.headstone-when`; the stepper is `.headstone-step` with `button[data-step="-1"]`, `button[data-step="1"]` and `.headstone-pos`. All inside the member's `section.reliquary`.

- [ ] **Step 1: Write failing tests** (keep the existing casefold test passing):

```python
def _reliq_fixture():
    party = {"members": [{"id": "vex", "name": "Vex", "kills": [
        {"date": "2026-04-19", "creature": "Goblin", "method": "Shortbow"},
        {"date": "2026-04-19", "creature": "Goblin", "method": "Dagger"},
        {"date": "2026-05-03", "creature": "Nonesuch Beast", "method": "Dagger"},
        {"date": "2026-05-20", "creature": "Goblin", "method": "Dagger"},
    ]}, {"id": "nil", "name": "Nil", "kills": []}]}
    log = {"entries": [{"session": 1, "date": "2026-04-19"}, {"session": 2, "date": "2026-05-03"},
                       {"session": 3, "date": "2026-05-17"}]}
    chapters = [{"starts_at_session": 1, "title": "One"}, {"starts_at_session": 3, "title": "Two"}]
    return party, log, chapters

def test_reliquary_rows_carry_chapter_and_session_breaks():
    party, log, chapters = _reliq_fixture()
    rows = render.compute_reliquary(party, [], log, chapters)["vex"]
    assert [r["chapter"] for r in rows] == ["One", "One", "One", "Two"]
    assert [r["new_chapter"] for r in rows] == [True, False, False, True]
    assert [r["new_session"] for r in rows] == [False, False, True, False]
    assert [r["index"] for r in rows] == [0, 1, 2, 3]

def test_reliquary_kill_off_the_log_takes_nearest_earlier_chapter():
    party, log, chapters = _reliq_fixture()
    rows = render.compute_reliquary(party, [], log, chapters)["vex"]
    assert rows[3]["date"] == "2026-05-20" and rows[3]["chapter"] == "Two"

def test_reliquary_token_missing_is_none_and_no_chapter_data_is_one_group():
    party, log, chapters = _reliq_fixture()
    assert render.compute_reliquary(party, [], log, chapters)["vex"][2]["token_url"] is None
    rows = render.compute_reliquary(party, [])["vex"]
    assert all(r["chapter"] is None for r in rows) and rows[0]["new_chapter"] is True
    assert render.compute_reliquary(party, [], log, chapters)["nil"] == []
```

- [ ] **Step 2: Run** `.venv/bin/pytest tests/test_compute.py -k reliquary -v` — expect the three new tests to FAIL.

- [ ] **Step 3: Extend `compute_reliquary`.** Chapter of a kill: find the latest log session whose date is `<=` the kill date (the first session if none), then the chapter with the greatest `starts_at_session <=` that session. Pass `data["session_log"]` and `authored["chapters"]` from `compute_all`.

- [ ] **Step 4: Run the same pytest command** — expect PASS.

- [ ] **Step 5: Rewrite `_reliquary.html`.** Keep the section head. When the member has no rows, render `<p class="reliquary-empty">` with the copy "None have fallen by this hand yet." and stop. Otherwise:

```
.graveyard-wrap                         (grid: 1fr 380px, gap 56px)
  .graveyard
    for each row:
      on new_chapter (and chapter is not None): .graveyard-head  title · rule · "N fallen"
      <button class="stone[ new-session]" aria-label="CREATURE, DATE" aria-pressed="false" data-…>
        <img src=token_url alt="" loading="lazy">   or <span class="pip-placeholder">
  .headstone-col
    .headstone        server-rendered with the LAST row (latest kill)
    .headstone-step   Earlier · "N of N" · Later
```

`data-verse` and `data-note` use `{{ row.verse | e }}` (attribute-escaped; JS reads them back as HTML). `data-when` is `date_label · CR cr_label`, also escaped. The latest stone gets `aria-pressed="true"` and class `is-pinned`.

- [ ] **Step 6: Replace the Reliquary CSS.** Fixed values: stones 44px round, `gap: 8px 6px`, `.new-session { margin-left: 14px }`, resting opacity 0.72, full opacity plus a 2px `--brass-hi` ring (offset 2px) on hover/focus, a `--seal` ring on `.is-pinned`. Headstone: `min-height: 470px; padding: 44px 36px 28px; border: 1px solid var(--rule-strong); border-radius: 190px 190px 2px 2px; background: var(--ink-soft)`, centred column, token 92px, creature in the 12px tracked IBM Plex label style in `--brass-hi`, verse 25px EB Garamond, note 17px italic `--paper-dim`, `.headstone-when` pinned to the bottom above a `--rule` line. Stepper buttons: transparent, `1px solid var(--rule-strong)`, min-height 44px. Delete the `.fallen` rules and the unused `.reliquary-chapter` rules; keep `.reliquary` and `.reliquary-empty`.

### Task 3: Headstone behaviour, render and visual check

**Files:**
- Modify: `build/templates/_script.html` (add one IIFE before the map viewer IIFE, which must stay last)
- Modify: `CLAUDE.md` (one line each where it describes the Across the Ages tooltip and the Reliquary, if it does; otherwise none)
- Regenerate: `site/index.html`

**Interfaces:**
- Consumes: the Task 2 markup contract.

- [ ] **Step 1: Add the Reliquary IIFE.** Per `section.reliquary`: `pinned` starts at the `.is-pinned` stone's `data-i`. `show(i)` fills the headstone from that stone's data attributes (`innerHTML` for verse and note, `textContent` for the rest; swap the token `src`, or show the placeholder when `data-token` is empty) and sets `.headstone-pos` to "i+1 of N". Stone `mouseenter`/`focus` → `show(i)`; `mouseleave`/`blur` → `show(pinned)`; `click` → move `is-pinned` and `aria-pressed`, set `pinned`. Step buttons clamp `pinned ± 1` to `[0, N-1]`, pin and show it, and are `disabled` at the ends.

- [ ] **Step 2: Run the full suite** `.venv/bin/pytest tests/` — expect all PASS.

- [ ] **Step 3: Render** `.venv/bin/python build/render.py` — expect "validation passed" and a written `site/index.html`.

- [ ] **Step 4: Visual check** with the preview server (`python3 -m http.server 8765 --bind 127.0.0.1 --directory site`), hard-refreshing for the CSS. On the character with the most kills and the one with none, confirm:
  - the chart is one fixed-size panel; the last column carries the total;
  - hovering empty space above a short early column opens that column's tooltip, with the tally line;
  - the Reliquary fits in under a screen; hovering previews, clicking pins, Earlier/Later step and stop at the ends;
  - an annotation containing `·` displays correctly in the headstone;
  - the zero-kill character shows the empty line and a flat chart;
  - Tab reaches columns, stones and stepper with a visible focus ring;
  - no console errors, and the tab switcher and Map tab still work.

- [ ] **Step 5: Stop.** Leave everything uncommitted on `site/tally-and-graveyard` and report what was checked.
