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
- `example.md` in this skill's folder: one scene told twice, first as a record of the table and then as a chapter of the novel. It shows the method. Don't reuse its lines.

### What the chapter is

The Chronicle is a high fantasy novel about this campaign, one chapter per session. The player characters are its epic heroes. The forces against them are its villains, and the reader should feel them as a threat.

The sources are testimony. The transcript is the witness recordings: it gives exactly what happened and who did it, in whatever order the table happened to play it. The log, the module and the earlier chapters fill in the places, the people and their motives. Your job is the novelist's: take that testimony and write the chapter of the novel it describes. A novelist does not write "one of them did this, then another did that, then a third did something else", even when that is exactly what the testimony says. The novel builds scenes, chooses what matters, and puts the reader inside the world and the people in it.

### Fixed and free

Fixed. The chapter may not change or contradict these:

- what happened, and how it came out
- who did each thing that mattered, and who said each line that matters
- the substance of what was said
- what the party learned, and when
- the names of people, places and things
- the order of events where one leads to the next

Free. Invent these wherever the story needs them, without a source:

- sensory detail: light, heat, smell, sound, the look and feel of a thing
- what a character thinks, feels, notices, remembers or fears
- gesture, reaction, silence, and small connecting action: who climbs where, who looks at whom
- how a line is delivered, and the order in which talk and discovery unfold inside one scene
- compression: several exchanges told as one, an uneventful hour told in a sentence

The test for an invention: if a player at the table read it, would they say "that's not what happened"? Then it touches a fixed fact and is wrong. Would they say "yes, that's how it was"? Then it is the texture the novel needs.

### Plan

Before any prose, save `build/.chronicle/session-N/plan.md`:

- **Spine.** One or two sentences on what this chapter is about: the question it turns on or the change it brings, not a list of events.
- **Set pieces.** The two to four scenes that carry the chapter. For each one:
  - what it is about underneath the events: the idea that organises it
  - whose eyes the reader is mostly behind
  - what each hero in it wants or fears
  - where it turns
  - the transcript beats it draws on, with timestamps
- **The opposition.** How the forces against the party are felt in this chapter, even when they are off stage, using only what the party has seen or learned.
- **Compressions.** What gets a paragraph or a sentence instead of a scene, and what goes to the silent roll.

### Write

Write each set piece as a scene:

- Open on whatever struck the people who walked in. Keep a detail or two and let the rest arrive where the story uses it. Never set down the module's read-aloud description, or the GM reading it, as a list of a room's contents.
- A scene does not give everyone at the table a beat. Weight follows what matters: show in full the moments that change something, from inside whoever has the most at stake, and give the rest as the shape of what happened. In a fight, the shape is who was pressing and who was giving ground, not who struck and who missed.
- Let the reader into the heroes: what they notice, what they make of it, what it costs them. A discovery lands harder when we are inside the one who makes it.
- Everything outside the set pieces is told briefly, to carry the reader from one scene to the next.

The voice and the rules:

- Narrated by Volo, with his voice, flourishes and asides, as in the previous entry. He tells the story as it was told to him by people who were there, so he knows what each of them saw, thought and felt, and can write from inside any of them. The scenes are told close to the characters, as if he stood among them. He steps forward in his own voice now and then, for an aside or a hint at what he knows now. Signed `V.G.` on its own last line.
- It picks up where the previous entry left off, as the next section of one long story. Characters, items and concepts the reader has already met are not re-introduced.
- No game-mechanic language. Translate dice, spells-as-rules, hit points, turns and saves into narrative.
- Dialogue carries the substance of what the characters said, in the chronicle's diction: no contractions, table chatter removed. If a line already sounds like its character, keep it; if not, rewrite it the way that character would say it. Where the GM or a player stumbles, restarts a line or says the same thing twice, print the one line that was meant. When the party talks something over, render it as an exchange that moves the scene, and cut the lines that don't. A table joke stays only when it was in character and serves the scene. If you can't tell who said a line that matters, ask the user.
- Aim for about 3000 words, and try to stay under 4000. The set pieces get the words. Smaller events that don't move the plot go in the silent roll instead of the prose.
- Check significant references to earlier events, dates, or things the party already knows against the whole session log, not just the first mention you find. Work out elapsed time from the log's dates, not from what was said at the table.
- Use the source material for colour, never to reveal what the party has not learned. Volo may hint that he knows more and promise it for a later chapter.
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

### Reviewers

Before the draft goes to the user, have it read by two reviewers that did not write it: one checks the facts, the other reads it as an editor. Dispatch both at once, each as a sub-agent (`subagent_type: "general-purpose"`, `model: "opus"`; never a fork, which would inherit this conversation). Each prompt is the body below with the bracketed fields filled in, and nothing else: no summary of the session, no account of how the draft was written, no opinion of it.

The fact-checker:

    You are fact-checking a draft chapter of a D&D campaign chronicle.
    You did not write it. Read these:

    - the guidance the draft must meet: [repo]/.claude/skills/chronicle/SKILL.md
      (the "1. Draft" section, down to "### Reviewers")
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
    reactions, connecting action) is allowed and is not a finding.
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

    Report only. Do not edit any file.

The editor:

    You are the editor of a high fantasy novel written from a D&D
    campaign, one chapter per session. You did not write this chapter.
    Read these:

    - the guidance the draft must meet: [repo]/.claude/skills/chronicle/SKILL.md
      (the "1. Draft" section, down to "### Reviewers")
    - the worked example: [repo]/.claude/skills/chronicle/example.md
    - the writer's plan: [repo]/build/.chronicle/session-[N]/plan.md
    - the draft: [repo]/build/.chronicle/session-[N]/story.md
    - the table transcript the chapter was built from: [transcript path]
    - the previous chapter, for the voice: the session [N-1] entry in
      [repo]/build/authored/sessions.json

    Facts are someone else's job. Read the draft as a novel, and flag:

    - passages that give each character a beat of about the same
      weight, as the table took turns, instead of choosing what
      matters; in a fight, that is a blow-by-blow account of who
      struck, who missed and who fell
    - a set piece told in summary, or a scene with no turn
    - places where the reader cannot see, hear or feel where they are
    - a discovery or a blow that lands with no one inside it: no
      thought, no reaction, no cost
    - table jokes or chatter that break the tone of the story
    - opposition that is absent or toothless where the party has seen
      or learned enough for it to be felt
    - minor beats that take more room than they earn, and big ones
      that are hurried
    - Volo stepping in mid-scene where the scene should carry itself

    Return a list of findings. For each: the paragraph (count from the
    first paragraph after the title), the text, what is wrong, and
    what the scene could be instead, in a sentence or two. If a
    paragraph is fine, say nothing about it.

    Report only. Do not edit any file.

Check each finding yourself before acting on it: a fact finding against the sources, an editor's finding against the guidance and the example. Fix the ones that hold, and update `plan.md` if a scene changes shape. Do not settle a finding by guessing: one that turns on something only the user knows, such as whether a line was said in character, goes to the user as a question.

When the draft is done, report the chapter's spine and set pieces, where the party stands in each storyline, the judgement calls you made, anything you could not pin down, and what each reviewer found: what you fixed, what you rejected and why, and the questions left for the user.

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
