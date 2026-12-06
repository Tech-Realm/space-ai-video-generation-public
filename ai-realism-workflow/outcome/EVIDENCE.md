# Evidence: ai-realism-workflow

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check ai-realism-workflow`.

## Checks

```yaml
checks:
  - name: asset-sheet-template
    run: "python3 code/check_shotlist.py outcome/fixtures/shotlist.json"
    expect_stdout: "OK"
rubric:
  - "Asset sheets approved before scenes."
  - "Each scene has 2-4 takes."
  - "Transitions match pose/size and continue the move."
```

## Version 1.0.0: 7 of 7 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T10:10:37 | codex | default | darwin-a8f040c2 | PASS | 0.04 |
| 2026-12-04T17:56:00 | codex | default | darwin-a8f040c2 | PASS | 0.08 |
| 2026-12-04T17:56:00 | codex | default | darwin-a8f040c2 | PASS | 0.1 |
| 2026-12-04T17:56:01 | codex | default | darwin-a8f040c2 | PASS | 0.08 |
| 2026-12-04T18:07:52 | codex | default | darwin-a8f040c2 | PASS | 0.13 |
| 2026-12-04T18:07:52 | codex | default | darwin-a8f040c2 | PASS | 0.11 |
| 2026-12-04T18:07:52 | codex | default | darwin-a8f040c2 | PASS | 0.25 |

## Inputs (fixtures)

- `outcome/fixtures/shotlist.json`

