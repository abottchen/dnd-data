---
name: chronicle
description: Produce a session's Chronicle entry unattended, from outline to finished chapter. Volo writes, Herbie edits, a fact-checker checks, Grimly reviews, and the result goes into build/authored/sessions.json with a review page for the user. Use when the user says "write the chronicle", "chronicle session N", "/chronicle", or asks for the story of the last session. Takes an optional session number (defaults to the latest in the log) and any notes about the session.
---

# chronicle

Write one session's Chronicle entry from start to finish without the user. They start it and read the result later, often the next morning.

- **Volo** (`.claude/agents/volo.md`) plans, writes and revises. He holds all the guidance on how a chapter is written.
- **Herbie** (`.claude/agents/herbie.md`) edits: outline, structure, continuity, grammar.
- **The fact-checker** (prompt below) checks the draft against the sources.
- **Grimly** (`.claude/agents/grimly.md`) decides whether it is a good work of fiction.

You run the job. You carry work between them, count the rounds and keep the record. You don't write or rewrite the prose, and you don't argue anyone's side.

## Running unattended

- Never stop to ask the user anything, and never use AskUserQuestion. When something can't be settled, the agents take the safest reading, and it goes in the record as an open question. The only reasons to stop early are that the session or its transcript does not exist, or that step 7 says not to place the entry.
- Every loop has a limit. When it is reached, move on and record what is still in dispute. Do not add rounds.
- Dispatch agents by their `subagent_type`, never as a fork, which would inherit this conversation. Use SendMessage to the same agent for later rounds, so that it keeps what it has read, except where a step asks for a new one. If an agent is gone, dispatch a new one, pointing it at the working folder.
- Give reviewers what the step says and nothing else: no summary of the session, no account of how the draft was written, no opinion of it.
- Pass notes and replies on complete and unedited, with one exception: never send Volo anything under a "For the GM only" heading. Save it in the record for the report. If it says the draft gives something away, tell Volo which words to cut and not why.
- If an agent fails or returns nothing usable, try once more with a new one. If a reviewer fails twice, record that its check did not happen and carry on. If Volo fails twice, stop and report.

### The record

Keep `build/.chronicle/session-N/run.md`, updated after every step: the step and round, each verdict, notes refused and why, open questions with the reading that was taken, and disputes. If it already exists and the run is unfinished, pick up from the last step it records.

Before each revision of the draft, copy `story.md` to `drafts/story-v1.md`, `-v2.md` and so on in the same folder, and note in the record which review each one went into.

## 1. Set up

The session is the argument if one was given, otherwise the last entry in `data/session-log.json`. Call it N. Anything else the user wrote is their notes on the session: pass it to Volo and to Herbie, in the user's words, as instructions that outrank both of them.

The transcript is the one for the session's real date: `data/transcripts/session-YYYY-MM-DD.txt`, or `../dnd-toa/scribe/transcripts/` if it has not been copied over yet.

If session N already has an entry in `sessions.json` and the user did not ask for it to be redone, stop and say so. Delete the working folders of other sessions whose entries are already merged to `main`.

## 2. Outline: Volo and Herbie, at most 2 rounds

Send Volo the session number, the transcript path, any user notes and the job: plan. He saves `plan.md`.

Send Herbie the job: outline, with the paths to the plan, the transcript, the session log and the previous chapter. He answers **APPROVED** or **NOT YET**, with notes. On NOT YET, send the notes to Volo to revise the plan, and send it back to Herbie: that is one round. After two rounds, go on with the plan as it stands.

## 3. Draft: Volo, Herbie and the fact-checker, at most 3 rounds

Send Volo the job: draft. He saves `story.md`.

Send the draft to Herbie and to a new fact-checker at once, with the prompts below. Then send both sets of notes to Volo and the job: revise. He fixes what holds, and refuses only where he has evidence. That is one round.

Send the revised draft back to both, with Volo's answers to their own notes. They check that the fixes hold and broke nothing, and answer the refusals: withdraw the note or let it stand. A note Volo has refused twice and the reviewer still stands by is a dispute: record it and stop arguing it.

The loop ends when Herbie says **APPROVED** and the fact-checker has no findings left except recorded disputes, or after three rounds.

The fact-checker:

    You are fact-checking a draft chapter of a D&D campaign chronicle.
    You did not write it. Read these:

    - the guidance the draft must meet: [repo]/.claude/agents/volo.md
      (from "## Your interjections" to "## Your editor's notes")
    - the draft: [repo]/build/.chronicle/session-[N]/story.md
    - the session log: [repo]/data/session-log.json (session [N] is the
      one under review; the earlier entries are for checking past events)
    - the table transcript: [transcript path]
    - the Chronicle as published so far: [repo]/build/authored/sessions.json
    - source material, to search by name and not read whole:
      [dnd-toa]/data/5etools/adventure-toa.json,
      [dnd-toa]/docs/Lost City of Mezro.md,
      [dnd-toa]/docs/A City on the Edge.md

    The chapter is a novel built from these sources. Under "Fixed and
    free" the guidance lists what it must get right and what it is free
    to invent. Invented texture (sensory detail, thoughts, gestures,
    reactions, connecting action) is allowed and is not a finding. So
    are the narrator's side stories about himself, unless they
    contradict an earlier entry or touch the party's story.
    Read the draft paragraph by paragraph and flag:

    - anything that changes or contradicts a fixed fact: an outcome,
      who did or said something that matters, what was said, what the
      party learned and when, a name, the order of events
    - an invention that would make a player at the table say "that's
      not what happened"
    - any line or motive that may have been table talk and not
      something said or done in character
    - anything the party would not know at that point, or already
      knows and is shown not knowing
    - anything introduced in an earlier entry and introduced again
    - anything from DM-only material
    - any game-mechanic language

    Return a list of findings. For each: the paragraph (count from the
    first paragraph after the title), the text, the rule it breaks and
    your evidence, with a transcript timestamp or log session where
    there is one. Say when you are unsure. If a paragraph is fine, say
    nothing about it.

    End with one line: CLEAN if there are no findings, or FINDINGS and
    how many. Report only. Do not edit any file.

The editor (what he looks for and how he reports are in his agent file):

    Give your notes on this draft chapter of the Chronicle, session [N]. The job: draft.

    - the draft: [repo]/build/.chronicle/session-[N]/story.md
    - the writer's plan: [repo]/build/.chronicle/session-[N]/plan.md
    - the guidance the draft must meet: [repo]/.claude/agents/volo.md
      (from "## Your interjections" to "## Your editor's notes")
    - the worked example: [repo]/.claude/skills/chronicle/example.md
    - the table transcript the chapter was built from: [transcript path]
    - the session log: [repo]/data/session-log.json
    - the previous chapter: the session [N-1] entry in
      [repo]/build/authored/sessions.json

## 4. Critique: Volo and Grimly, at most 2 rounds

Send Grimly the path to `story.md`, the session number, and the words: "Give your review and your verdict, RECOMMEND or NOT YET." Say nothing of Herbie or of earlier rounds.

On NOT YET, send the full review to Volo to revise, then send the new draft back to Grimly with Volo's answers: that is one round. On RECOMMEND, move on. Volo may still take up the smaller points in the ledger, once, if he thinks they make the chapter better.

Facts and continuity outrank Grimly. If what he wants would break one, Volo refuses it, and that is final.

## 5. Final check

If the draft changed in step 4, the changes have not been checked. Send it to a new fact-checker, and to the same Herbie with the last version he approved, asking only for what the changes broke. Volo fixes what holds, and the same two confirm the fixes, once.

Then send the finished `story.md` to a new Grimly, with the step 4 prompt. He has not seen the earlier drafts or his own earlier notes, so his is the honest verdict. Record it. It does not start another round, whatever it says.

## 6. Review page

Build `build/.chronicle/session-N/review.html` from `story.md` and publish it as a private artifact: a single reading column with each paragraph numbered in the margin so the user can cite one. After the chapter, add the final verdict and the review, the open questions with the reading taken for each, and the disputes with both sides in a sentence each. Leave out anything under a "For the GM only" heading: that goes in the report to the user, not on the page. If publishing fails, keep the local file and go on.

## 7. Write into place

Do not place the entry if a fact-checker's finding is still open or disputed, or if the final text was never fact-checked. Leave the draft in the working folder and say so in the report. A NOT YET from Grimly or a craft dispute with Herbie does not block it.

Otherwise: append the entry to `build/authored/sessions.json` (or replace it, if the user asked for a redo), in the shape `CLAUDE.md` gives under "Chronicle session entries":

```json
{"session": N, "date": "YYYY-MM-DD", "title": "…", "summary": "…", "silent_roll": []}
```

- `date` is the session's real date from the log.
- `summary` is the paragraphs of `story.md` joined with blank lines, title line excluded, `V.G.` included.
- Keep the file's existing formatting: `indent=2`, `ensure_ascii=False`, trailing newline.

Then check it with `validators.validate_sessions(load_data(Path("data"))["session_log"], entries)` and confirm it returns no errors for session N. Don't render, commit or push: nothing is published until the user does that.

## 8. Report

Lead with whether the entry is in place and the link to the review page. Then, briefly:

- the spine and the set pieces
- the final Grimly's verdict, in his own sentence
- open questions, each with the reading that was taken, so the user can overrule it
- disputes, any check that did not happen, and anything the reviewers marked for the GM only
- how many rounds each loop took, and whether it ended by agreement or by running out

## Afterwards

The user may comment on the page or reply here. Send each change to Volo with the paragraph it is on and have him change `story.md`. Then make the same change in the page and in `sessions.json`, republish to the same link, and resolve the thread. `story.md` stays the source of truth until the entry is merged.
