---
name: chronicle
description: Write the Chronicle entry for a session as a Volo-narrated story chapter, put it up as an artifact for review, apply the review comments, and write it into build/authored/sessions.json. Use when the user says "write the chronicle", "chronicle session N", "/chronicle", or asks for the story of the last session. Takes an optional session number; defaults to the latest session in the log.
---

# chronicle

Write one session's Chronicle entry, get it reviewed, and put it in place. Three phases: draft, review, write into place. Stop after each of the first two and wait for the user.

The target session is the argument if one was given, otherwise the last entry in `data/session-log.json`. Call it N below.

## 1. Draft

Read, in this order:

- The session N entry in `data/session-log.json`. This says what the party did. When it and the transcript disagree, ask the user why.
- The previous session's entry in `build/authored/sessions.json`. This is the voice and the place the story left off.
- `data/party.json` for the current party.
- The table transcript for the session's real date: `data/transcripts/session-YYYY-MM-DD.txt`, or `../dnd-toa/scribe/transcripts/` if it has not been copied over yet. Read all of it. It supplies specific detail and quotable lines.
- The source material in `../dnd-toa` for the places, NPCs and events the session touched: `data/5etools/adventure-toa.json` (Tomb of Annihilation), `docs/Lost City of Mezro.md`, `docs/A City on the Edge.md`. Search it for the session's names; don't read it whole. Work out where the party stands in each storyline.

Then write the chapter:

- Before writing, identify the big things that happened in the session, the ones that need detailed storytelling, and go into depth on those.
- A compelling narrative of everything the party did in the session, in the form of an action-oriented fantasy novel like The Lord of the Rings. Paint a vivid picture of the world and treat the characters as the epic heroes of the story.
- Narrated by Volo, with his voice, flourishes and asides, as in the previous entry. Signed `V.G.` on its own last line.
- It picks up where the previous entry left off, as the next section of one long story. Characters, items and concepts the reader has already met are not re-introduced.
- No game-mechanic language. Translate dice, spells-as-rules, hit points, turns and saves into narrative.
- Quotes come from the transcript, recast into the chronicle's diction (no contractions, table chatter removed), with substance and tone preserved. If a line already sounds like its character, keep it. If it does not, rewrite it the way that character would say it. Where the GM or a player stumbles, restarts a line or says the same thing twice, print the one line that was meant.
- Where the party talks something over, prefer the characters' own lines from the transcript to a summary of what was said. If you can't tell who said a line, ask the user.
- Aim for about 3000 words, and try to stay under 4000. Smaller events that don't move the plot go in the silent roll instead of the prose.
- A place is told through what the characters notice and do there. Never set down the module's read-aloud description of a room, or the GM reading it in the transcript, as a list of its contents. Lead with what stopped whoever walked in, keep a detail or two, and let the rest arrive where the story uses it.
- Check significant references to earlier events, dates, or things the party already knows against the whole session log, not just the first mention you find. Work out elapsed time from the log's dates, not from what was said at the table.
- The session log shows what they did; the source material fleshes out the world around it. Use the source for colour, never to reveal what the party has not learned. Volo may hint that he knows more and promise it for a later chapter.
- The story is told from the perspective of what the party knows, or thinks it knows, at the time the scene is playing. Volo can have asides where he claims to know more now, since he writes after the fact, but the party does not.
- Nothing from DM-only material: `../dnd-toa/dm-notes-*.md`, the log's "DM notes" sections, or anything in the log marked as not reached this session.
- No real player names anywhere (see Privacy in `CLAUDE.md`).
- Plain paragraphs separated by blank lines, no headings. A major scene change gets a paragraph of `* * *`.

Save it as `build/.chronicle/session-N/story.md`: a `# Title` line, the paragraphs, then `## Silent roll` with `- ` items or `(none)`.

The silent roll:

- It lists things that happened in the session but are not interesting from a storytelling perspective: real events, too small to spend words on. One short bullet each.
- It is not a list of items picked up, and not a record of who killed what. The site already has the inventory and the kill log. If an item or a kill is significant enough to mention, it belongs in the story.
- Nothing in it repeats what the story already says.

If something is unclear, ask the user rather than guessing.

### Reviewer

Before the draft goes to the user, have it checked by a reviewer that did not write it. Dispatch one sub-agent (`subagent_type: "general-purpose"`, `model: "opus"`; never a fork, which would inherit this conversation). Its prompt is the body below with the bracketed fields filled in, and nothing else: no summary of the session, no account of how the draft was written, no opinion of it.

    You are reviewing a draft chapter of a D&D campaign chronicle. You
    did not write it. Read these:

    - the guidance the draft must meet: [repo]/.claude/skills/chronicle/SKILL.md
      (the "1. Draft" section, down to "### Reviewer")
    - the draft: [repo]/build/.chronicle/session-[N]/story.md
    - the session log: [repo]/data/session-log.json (session [N] is the
      one under review; the earlier entries are for checking past events)
    - the table transcript: [transcript path]
    - the Chronicle as published so far: [repo]/build/authored/sessions.json
    - source material, to search by name and not read whole:
      [dnd-toa]/data/5etools/adventure-toa.json,
      [dnd-toa]/docs/Lost City of Mezro.md,
      [dnd-toa]/docs/A City on the Edge.md

    Read the draft paragraph by paragraph against every rule in the
    guidance. In particular, flag:

    - any detail you cannot trace to the log, the transcript or the
      source material
    - any line or motive that may have been table talk and not
      something said or done in character
    - anything the party would not know at that point, or already
      knows and is shown not knowing
    - anything introduced in an earlier entry and introduced again
    - anything from DM-only material

    Return a list of findings. For each: the paragraph (count from the
    first paragraph after the title), the text, the rule it breaks and
    your evidence, with a transcript timestamp or log session where
    there is one. Say when you are unsure. If a paragraph is fine, say
    nothing about it.

    Report only. Do not edit any file.

Check each finding yourself against the sources before acting on it. Fix the ones that hold. Do not settle a finding by guessing: one that turns on something only the user knows, such as whether a line was said in character, goes to the user as a question.

When the draft is done, report where the party stands in each storyline, the judgement calls you made, anything you could not pin down, and what the reviewer found: what you fixed, what you rejected and why, and the questions left for the user.

## 2. Review

Build `build/.chronicle/session-N/review.html` from `story.md` and publish it with the Artifact tool: a single reading column with each paragraph numbered in the margin so the user can cite one. Give the user the link.

The user reviews by commenting on the artifact. For each comment sent to you: read the thread, make the change in `story.md` and in the page, republish to the same link, and resolve the thread. `story.md` stays the source of truth.

Wait for the user to say the draft is good before going on.

## 3. Write into place

Append the entry to `build/authored/sessions.json`, in the shape `CLAUDE.md` gives under "Chronicle session entries":

```json
{"session": N, "date": "YYYY-MM-DD", "title": "…", "summary": "…", "silent_roll": []}
```

- `date` is the session's real date from the log.
- `summary` is the paragraphs of `story.md` joined with blank lines, title line excluded, `V.G.` included.
- Keep the file's existing formatting: `indent=2`, `ensure_ascii=False`, trailing newline.

Then check it with `validators.validate_sessions(load_data(Path("data"))["session_log"], entries)` and confirm it returns no errors. Don't render, commit or push; `/build-prose` and the user do that.

Once the entry is in `sessions.json`, nothing reads `build/.chronicle/session-N/` again. At the start of a run, delete the working folders of sessions whose entries are already merged to `main`.
