# Configuration

The ProRouter provider block is standard OpenCode configuration. The canonical file is [`configs/opencode.json`](../configs/opencode.json).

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

## Field reference

| Field | Value | Notes |
| --- | --- | --- |
| `npm` | `@ai-sdk/openai-compatible` | OpenCode's OpenAI-compatible adapter; required for ProRouter |
| `name` | `ProRouter` | Display name in the model picker |
| `options.baseURL` | `https://www.prorouter.in/v1` | Note the `www.` prefix and `/v1` suffix |
| `options.apiKey` | `{env:PROROUTER_API_KEY}` | Reads the key from the environment — never hardcode it |
| `models` | map of model id → config | Each key is a **model id** exactly as published by ProRouter |

## Adding or removing models

Add entries under `models` using ids from the official sources:

- `GET https://www.prorouter.in/v1/models` (the live catalog)
- https://www.prorouter.in/models (model directory)

```json
"some-model-id": { "name": "Human Readable Name" }
```

Only add ids you have verified; unknown ids will fail at request time.

## Where config lives

OpenCode reads configuration from its config directory (see the official OpenCode docs for precedence). Typical locations:

- Linux/macOS: `~/.config/opencode/opencode.json`
- Windows: `%USERPROFILE%\.config\opencode\opencode.json`

If you already have an `opencode.json`, merge only the `provider.prorouter` block instead of overwriting the file. The helper scripts back up the existing file first.

## Related environment variables

| Variable | Purpose |
| --- | --- |
| `PROROUTER_API_KEY` | API key used by `{env:PROROUTER_API_KEY}` |
| `PROROUTER_BASE_URL` | Optional override used by `scripts/verify_connection.py` (defaults to `https://www.prorouter.in/v1`) |
| `PROROUTER_MODEL` | Optional default model for `verify_connection.py` |

## Anthropic-compatible clients (Claude Code)

Not OpenCode, but related: point Anthropic SDK clients at the site root with the same key — see [troubleshooting.md](troubleshooting.md#claude-code--anthropic-clients).
