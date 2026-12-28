# prorouter-opencode — ProRouter for OpenCode

> **Official integration** maintained by **ProRouter / Aixphonic** ([prorouter.in](https://www.prorouter.in/)).

Ready-to-use configuration, setup scripts, and a connection verifier that wire [OpenCode](https://opencode.ai/) (and other OpenAI-compatible coding agents) to the ProRouter AI gateway.

## What's inside

```text
configs/    opencode.json (full) and opencode.example.json (template)
scripts/    setup.sh, setup.ps1 (safe install with backup), verify_connection.py
docs/       installation, configuration, supported models, troubleshooting
examples/   minimal config + Claude Code environment snippets
tests/      offline tests for configs and the verifier
```

## Quickstart

```bash
# 1. Set your key (see docs/installation.md for Windows)
export PROROUTER_API_KEY="pro_sk_live_your_key"

# 2. Install the provider config (backs up any existing opencode.json)
./scripts/setup.sh            # Windows: .\scripts\setup.ps1

# 3. Verify
python3 scripts/verify_connection.py --chat

# 4. Run OpenCode and pick model prorouter/deepseek-v4.1-flash
opencode
```

Expected verifier output ends with:

```text
OK      : ProRouter is reachable and accepted a chat completion.
```

## The configuration

```json
{
  "$schema": "https://opencode.ai/config.json",
  "provider": {
    "prorouter": {
      "npm": "@ai-sdk/openai-compatible",
      "name": "ProRouter",
      "options": {
        "baseURL": "https://www.prorouter.in/v1",
        "apiKey": "{env:PROROUTER_API_KEY}"
      },
      "models": {
        "deepseek-v4.1-flash": { "name": "DeepSeek V4.1 Flash" },
        "qwen3.8-27b": { "name": "Qwen3.8 27B" },
        "deepseek-v4.1-flash-1214-free": { "name": "DeepSeek V4.1 Flash 1214 (launch offer)" }
      }
    }
  }
}
```

- Base URL: `https://www.prorouter.in/v1` (note the `www.` prefix).
- The key is read from the environment — never hardcode it in config.
- Model ids come only from ProRouter's official documentation; see [docs/supported-models.md](docs/supported-models.md).

## Platform support

| Platform | Install | Notes |
| --- | --- | --- |
| Windows | `.\scripts\setup.ps1` (`-DryRun` to preview) | Config: `%USERPROFILE%\.config\opencode\opencode.json` |
| Linux | `./scripts/setup.sh` (`--dry-run` to preview) | Config: `~/.config/opencode/opencode.json` (respects `$XDG_CONFIG_HOME`) |
| macOS | same as Linux | Config: `~/.config/opencode/opencode.json` |

Both scripts back up an existing `opencode.json` to `opencode.json.bak-<timestamp>` before writing, and never touch your API key.

## Verifier exit codes

| Code | Meaning |
| --- | --- |
| 0 | OK (models listed; chat OK with `--chat`) |
| 1 | Missing key, unreachable host, or non-auth HTTP error |
| 2 | Authentication rejected (401/403) |
| 3 | Your model id is not in the public model list (listing-only mode) |

## Related: other coding agents

The same base URL works with any OpenAI-compatible client (Cline, Kilo Code, Cursor, Aider): set Base URL `https://www.prorouter.in/v1`, key from `PROROUTER_API_KEY`, and a verified model id. For Claude Code, use the Anthropic bridge — see [docs/troubleshooting.md](docs/troubleshooting.md#claude-code--anthropic-clients) and `examples/claude-code-env.*`.

## Tests

```bash
python3 -m pytest            # 9 offline tests: config validation + verifier behaviour
bash -n scripts/setup.sh     # shell syntax check (Linux/macOS CI)
```

## Limitations

- This repo configures OpenCode; it does not modify OpenCode itself.
- Model availability, free-tier designations, and rate limits change — verify with `scripts/verify_connection.py` and the official sources.
- Capability flags (tools, reasoning, vision) vary per model route.

## Documentation

- ProRouter API docs: https://www.prorouter.in/docs
- OpenCode docs: https://opencode.ai/docs/
- ProRouter OpenCode integration page: https://www.prorouter.in/integrations/opencode

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Security issues: [SECURITY.md](SECURITY.md).

## License

[MIT](LICENSE) © 2026 Aixphonic.

## Maintainer

ProRouter / Aixphonic — https://www.prorouter.in/ · https://www.aixphonic.com/