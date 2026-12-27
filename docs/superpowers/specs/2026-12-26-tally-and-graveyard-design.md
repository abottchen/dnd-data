# Across the Ages running tally and Reliquary graveyard

Date: 2026-12-26. Mockups: https://claude.ai/artifact/BUccyk3VgHf1EXuVj8Q7Kt
(artboards "Across the Ages: running tally" and "Reliquary").

## Why

Two sections of each character page grow with every session.

- **Across the Ages** draws one bar per kill date. At 28 dates the bars are
  slivers, and they keep narrowing.
- **Reliquary** prints one full-height row per kill. The longest is 63 rows,
  roughly 5,600px, and it grows every session.

Both should hold a fixed or near-fixed footprint without dropping any of the
information they show today.

## Goals and non-goals

- Goal: the chart keeps a fixed width and height however many sessions exist.
- Goal: the Reliquary fits 60+ kills in under a screen, and every verse,
  annotation, date and CR is still reachable.
- Goal: hover targets are generous. Nobody should hunt for a sliver.
- Non-goal: no change to authored data, prompts, schemas or the build pipeline.
- Non-goal: no phone layout. The site keeps its 1200px minimum width.
- Anti-goal: grouping the chart by chapter or month. Players do not think in
  chapters, and month rows grow downward without bound.

## Approaches considered

1. **Chart by chapter, one stacked bar per chapter.** Rejected: players are
   not aware of chapters, and the chapters are lopsided (9 / 52 / 2 kills).
2. **Chart by month.** Rejected: messy, and it grows downward forever.
3. **Single career strip.** One row, but blocks shrink to about 3px per kill
   at 300 kills.
4. **Running tally (chosen).** One column per kill date, as tall as the
   character's total so far, with a bright cap for that session's kills. The
   staircase shape stays readable when columns are thin.

For the Reliquary: a "latest five plus collapsibles" list was considered and
dropped in favour of the **token graveyard (chosen)**, which the mockup
confirmed.

## Across the Ages: running tally

Lives where the chart is now, in `_trials.html` under the "Across the Ages"
sub-head.

- **Columns.** One per party kill date, the same date set as today
  (`all_dates`). Equal width, `flex: 1 1 0`, 2px gap. Each column stacks a
  dim base (tally before the session) and a bright cap (kills that session).
  A session with no kills shows the base alone.
- **Scale.** Shared across the party: the y-axis tops out at the largest
  party member's total, rounded up to a tick step (20 up to 80, 40 up to 160,
  then 50). A character with 25 kills reads as visibly shorter than one with 63, as
  today's chart also scales to the party. *(Builder's call; say if each
  character should fill the panel instead.)*
- **Axes.** Faint gridlines at each tick with labels on the left. Month
  brackets under the columns, as today (`months`, year shown when it
  changes). The final column carries the total as a label.
- **Hover target.** Each column's hit area is the full height of the plot,
  not just the drawn bar. Hovering or focusing anywhere in the column's
  vertical band opens its tooltip and rings the cap.
- **Tooltip.** The existing shared `Tip`, with today's content (count, date,
  per-kill list with token, creature and method), plus one line: "Tally after
  this session: N". Unlike the mockup, kills are not merged and methods stay.
- **Compute.** `compute_sessions_chart` adds per-bar `before` and `after`
  totals and percentages against the shared top, plus `ticks`. `height_pct`
  and `party_max` go away with the old bars.

## Reliquary: token graveyard

Replaces the `<ul class="fallen">` list in `_reliquary.html`. Section head
and authored `reliquary_header` stay.

- **Layout.** Two columns: the graveyard on the left, a 380px headstone
  panel on the right.
- **Graveyard.** Every kill is a 44px round token button, in date order,
  grouped under chapter titles with a count, with a wider gap between
  sessions. Chapter grouping is kept because the mockup was approved with it;
  the titles act only as quiet section labels. Creatures with no token use the
  existing placeholder pip.
- **Headstone.** Arched panel showing the token, creature name, verse,
  annotation, and "date · CR". It opens on the latest kill, rendered
  server-side so it is complete without script.
- **Interaction.** Hover or focus previews a kill in the headstone; click
  pins it (red ring); leaving returns to the pinned kill. "Earlier" and
  "Later" buttons step the pin through the kills in order, with a "12 of 63"
  position readout.
- **Data.** `compute_reliquary` rows gain `token_url`, `chapter` (title) and
  `new_session` (bool). Verse and annotation ride on each button as data
  attributes, escaped for the attribute and inserted as trusted HTML, as now.
- **Empty state.** A character with no kills shows the existing
  `.reliquary-empty` line and no headstone.
- **Cleanup.** Remove the `.fallen` list styles and the unused
  `.reliquary-chapter` styles.

## Constraints

- Templates are normally locked; this is a deliberate design change to
  `_trials.html`, `_reliquary.html`, `_script.html` and `site/styles.css`.
- Use the existing palette tokens and typefaces. No new colours beyond a
  dimmer brass for the tally base.
- Keyboard focus visible on columns, tokens and buttons. Honour
  `prefers-reduced-motion` (no new motion is planned).
- Privacy rules are unaffected: nothing new is read from `data/`.

## Left to the builder

- Exact tick step thresholds and the dim-brass value.
- How the headstone script is structured in `_script.html`.
- Test updates in `tests/test_compute.py` for the changed chart and
  reliquary shapes.
