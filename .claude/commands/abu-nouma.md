---
description: Continue the «صالون أبو نومة» series. Produce the next episode (or the one named), schedule it on Metricool, and update the log.
argument-hint: [episode number or instruction, e.g. "11" or "حدّث الحلقتين 8 و9"]
---

Use the `abu-nouma-episode` skill. Read `series/abu-nouma/HANDOFF.md` and `series/abu-nouma/START_PROMPT.md`, then do the task below end to end without asking for step-by-step approval. The user granted full permissions on this machine.

- Produce the episode.
- Verify it, including loudness and VO intelligibility.
- Upload it and schedule all five platforms.
- Update the publishing log.
- Commit and push the kit.
- Report back with the file paths and the scheduled post IDs.

Task: $ARGUMENTS
(If empty: produce the next unproduced episode from SERIES_PLAN.md and schedule it on the next free slot day, two days after the last scheduled episode.)
