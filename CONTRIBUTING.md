# Contributing

Thanks for helping keep this OpenCode integration accurate.

## Ground rules

1. **Only documented model ids.** Every id in `configs/*.json` must appear on an official ProRouter page (integration page, `GET /v1/models`, or the model directory). Tests enforce this.
2. **No secrets.** Keys live in environment variables only; tests scan configs for literal `pro_sk_live_...` values.
3. **Match the official OpenCode schema.** Use `$schema: https://opencode.ai/config.json` and the `provider.<id>.npm / name / options / models` shape.
4. **Keep scripts safe.** Setup scripts must back up existing configs and support a dry-run mode.

## Running checks

```bash
python3 -m pytest            # config + verifier tests (offline)
bash -n scripts/setup.sh     # shell syntax
pwsh -NoProfile -Command "[System.Management.Automation.Language.Parser]::ParseFile('scripts/setup.ps1', [ref]$null, [ref]$null) | Out-Null"   # PowerShell syntax
```

## Adding a model id

1. Verify the id on https://www.prorouter.in/models or `GET https://www.prorouter.in/v1/models`.
2. Add it to `configs/opencode.json` with a readable `name`.
3. Add the id to `DOCUMENTED_MODELS` in `tests/test_configs.py` with a comment linking the source.
4. Run the tests.

## Reporting problems

Use the "Correction or suggestion" issue template with the official source URL and the date you verified it.

## Conduct and security

- [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)
- [SECURITY.md](SECURITY.md)
