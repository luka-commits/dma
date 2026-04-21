---
name: process-transcript
description: Process meeting transcripts — extract decisions, action items, and update workspace. Use this skill whenever the user pastes a meeting transcript, shares a transcript file, says "process this call", "here's the meeting notes", mentions a transcript, or wants to extract action items from a conversation. Also triggers on "/process-transcript". Even partial or rough transcripts should use this skill.
---

# Process Transcript

Take a meeting transcript (pasted text or file path), analyze it, save it to the right project folder, and update workspace task files.

## Step 1: Identify the Project

Check if the transcript mentions a known project. Active projects live in `context/projects/`:

If the project is obvious from the transcript content (client name, project name, attendees), proceed. If ambiguous, ask the user: "Which project does this belong to?" and list the folders in `context/projects/`.

If the project doesn't exist yet, ask whether to create a new project folder.

## Step 2: Analyze the Transcript

Extract these elements — keep everything as concise bullet points:

- **Date**: When the meeting happened (use YYYY-MM-DD format)
- **Attendees**: Who was on the call
- **Summary**: 2-4 sentence overview of what was discussed and decided. Dense, no fluff.
- **Action Items**: Every commitment made, tagged with who owns it: `[Luka]`, `[ClientName]`, etc. Use checkbox format `- [ ]`
- **Decisions**: Key decisions made during the call — things that change direction, scope, or approach
- **Key Info**: Any important facts, numbers, dates, or context worth preserving (optional — skip if nothing notable)
- **Follow-ups**: Anything that needs to happen next, with dates if mentioned

## Step 3: Save the Transcript

Save to: `context/projects/<project>/transcripts/YYYY-MM-DD-<short-description>.md`

Use this format (matching the existing convention):

```markdown
# Call: <Project Name> — <Short Description>
**Date**: YYYY-MM-DD
**Attendees**: Name1, Name2, ...
**Project**: <Project Name>

## Summary

<2-4 dense sentences>

## Action Items
- [ ] [Owner] Task description
- [ ] [Owner] Task description

## Decisions
- **Decision title** — explanation
- **Decision title** — explanation

## Key Info
- Relevant facts, numbers, context

## Follow-ups
- Next meeting: date/time if mentioned
- Items to revisit
```

Create the `transcripts/` directory if it doesn't exist for that project.

## Step 4: Update Workspace Files

After saving the transcript, update these files:

### tasks/next-actions.md
- Add Luka's action items to the appropriate @context section
- Format: `- [ ] Task description [project-tag] (added YYYY-MM-DD)`
- Choose the right context: @comms (follow-ups, messages), @deep-work (building/coding), @admin (invoices, forms), @errands (physical), @low-energy (can do tired)
- Don't duplicate items that already exist

### tasks/waiting-for.md
- Add items where someone else needs to deliver something
- Format: `- [ ] Person — what they owe [project-tag] (since YYYY-MM-DD)`
- Add under the "Active" section

### Project main file
- Read the project's main .md file (e.g., `context/projects/<project>/<project>.md`)
- Update the status/latest section to reflect what happened in this call
- Keep it concise — just update, don't rewrite the whole file

## Step 5: Confirm

After processing, give a brief summary:
- Where the transcript was saved
- How many action items were added (and to which files)
- Any decisions that change project direction
- Next steps or follow-up dates

## Important Notes

- The user's name is Luka — action items for "me", "I'll do it", etc. are `[Luka]`
- Transcripts may be messy (auto-generated, typos, filler words) — extract the signal
- If the transcript is in German, process it but write the output in English
- Dates mentioned as relative ("next Monday", "this Friday") should be converted to absolute dates based on today's date
- Don't over-extract — if something isn't clearly an action item or decision, skip it
