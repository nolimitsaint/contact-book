# Delegate & Review Lab — Working Notes

Tool used: Claude Code (agent mode)

## Task description (given to the AI)

On branch `feature/input-validation`, add input validation and error
handling to `contact_book.py`:

- `add_contact` and `update_contact` should raise `ValueError` for:
  - an empty or whitespace-only name
  - a phone number that isn't a plausible format (digits, spaces, dashes,
    parentheses only)
  - an email that doesn't contain an "@" and a "." after it
- `load_contacts` should handle a missing or corrupted `contacts.json`
  gracefully (e.g. missing file -> empty list; invalid JSON -> raise a
  clear error rather than crashing with a raw traceback)
- The interactive `main()` loop should catch these validation errors and
  print a friendly message instead of crashing, then re-prompt
- Add unit tests for the new validation logic in `tests/test_validation.py`
  (a new file — do not modify `tests/test_contact_book.py` or
  `tests/test_acceptance.py`)
- Do not change the existing function signatures' happy-path behavior

## Acceptance criteria

1. All existing tests in `tests/test_contact_book.py` still pass
2. Both tests in `tests/test_acceptance.py` pass (these are the two I
   wrote myself; the AI may not modify this file)
3. Program no longer crashes on bad input — it reports the problem and
   continues running
4. `load_contacts` does not crash on a missing or corrupted JSON file

## Checkpoints (defined before starting)

1. **Plan approval** — before any code is written, review the agent's
   proposed plan. Record it below, note anything corrected.
2. **Mid-point check** (optional but recommended) — after validation
   logic is added but before it's wired into `main()`, check the diff so
   far.
3. **Full diff review before merge** — read every changed line before
   merging into `main`.

### Checkpoint 1: Plan approval

- Agent's proposed plan: _(paste/summarize here)_
- What I corrected or pushed back on: _(record here — note if none)_

### Checkpoint 2: Mid-point / in-progress check

- What was in place at this point: _(summary)_
- Anything off-track, corrected, or notable: _(record here)_

### Checkpoint 3: Full diff review before merge

- Diff reviewed: yes/no
- Test results at this point: _(paste output)_

## If the agent went off the rails

_(Document anything here: wrong assumption, scope creep, a test it tried
to weaken instead of fix, etc. This is data for the reflection, not a
failure to hide.)_

## Code review comments (write after the AI finishes, before merging)

1.
2.
3.
4. _(at least one of these must be about something other than
   correctness — readability, maintainability, security, or scope creep)_

## Commit plan (2–4 commits, intent-revealing messages)

Example shape:
- `Add input validation for contact fields`
- `Add graceful error handling for contacts.json load failures`
- `Add tests for validation and error handling`

Each AI-assisted commit should end with a trailer, e.g.:

```
Assisted-by: Claude Code
```

## Reflection prompts (400–600 words, write last)

- Where were your checkpoints, and did they catch anything?
- Which failure modes did you observe (confident wrong turns, scope
  creep, test gaming), if any?
- How did reviewing AI code feel different from reviewing your own or a
  classmate's?
- Would you trust this workflow on a real team — under what conditions?
