# Verification

From the repository root, run the unit tests and the generated validator with Python 3.9 or later.

```sh
python3 -m unittest discover -s tests -v
python3 .github/scripts/validate_repo.py
```

The unit tests compare bundled example reports byte for byte and exercise date ordering, required fields, contact instructions and stop conditions. Each skill's folder contains the Claude Code prompt, exact expected output and run records. Eval cases are local and deterministic. Trigger lists distinguish one known application's next message from a batch tracker or cold outreach task.
