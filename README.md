# Needs Payload Check

A small offline troubleshooting CLI for the GitHub Actions `needs` context. It catches a bare `Object`, a single serialized job, an empty job map, or a job entry with no `result`. It reports the shape, not the job outcome, and never prints input fields or values.

```bash
printf '%s' '{"build":{"result":"success","outputs":{}}}' | python needs_payload_check.py
printf '%s' 'Object' | python needs_payload_check.py
```

Exit 0 means structurally usable for debugging; exit 1 means the shape is wrong. A failed job or a nonstandard result still passes this **shape** check. This is not a workflow linter or a substitute for an existing status check. It does not read workflow files, handle allowlists, or change GitHub settings. No dependencies beyond Python 3.

For workflows, pass the entire context using `${{ toJSON(needs) }}`. Avoid pasting production payloads into public issues: job outputs may contain private data.

Run the CLI checks: `python -m unittest -v`.

Reproduced on Windows, Python 3.14, with synthetic inputs against the unmodified alls-green action at [7744451](https://github.com/re-actors/alls-green/tree/77444515f1125484a82cba88a114635bbd65a486) for [issue #47](https://github.com/re-actors/alls-green/issues/47). This is an independent diagnostic; the upstream action and its policy are unchanged. No hosted runner was tested.
