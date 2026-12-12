# Read a single status

Use this recipe when a note should contain exactly one status. Read the whole
note before you report a value. A second status makes the note ambiguous,
even when the two values agree.

## Example

```text
Title: Paper garden
Status: ready
```

The result is `ready`. This synthetic example uses no private records.

1. Count lines that begin with the exact text `Status:` in column one.
2. Return `invalid` unless exactly one line matches.
3. Remove the prefix and trim spaces and tabs from both ends of the value.
4. Return `ready` or `waiting` if the value matches exactly. Otherwise return
   `invalid`.

For example, changing the value to `waiting` returns `waiting`. Adding a
second status line returns `invalid`.

## Check offline

Version 1.0.0 supports manifest schema 1 and CPython 3.11.x. Inspect all
three files before running the check in a clean offline environment.
From this directory, run the following command.

```sh
python3.11 -I -B checks/check.py
```

Expect `PASS single-status 1.0.0` and exit code 0. The check reads only the
bundled example and documentation. It needs no packages or network access.
A failed check exits with a nonzero code.
