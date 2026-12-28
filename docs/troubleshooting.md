# Troubleshooting

## Start with the verifier

```bash
python3 scripts/verify_connection.py --chat
```

It tells you exactly which layer fails: missing key (exit 1), network (1), auth rejected (2), or model not listed (3).

## `PROROUTER_API_KEY is not set`

- Linux/macOS: add `export PROROUTER_API_KEY="pro_sk_live_..."` to `~/.bashrc`/`~/.zshrc`, then `source` it.
- Windows: `setx PROROUTER_API_KEY "pro_sk_live_..."` and open a **new** terminal (or set `$env:PROROUTER_API_KEY` in the current session).
- OpenCode must be started from a shell where the variable is visible.

## `HTTP 401` / invalid API key

- Keys are shown once at creation and stored hashed; if you lost it, rotate/create a new key in the dashboard.
- Check you copied the full key (no trailing spaces or quotes).
- Per-key settings (spend limits, expiry, model allowlists) can reject requests — review the key in `/dashboard/keys`.

## Model not in the list (`exit 3`)

- The public `GET /v1/models` listing may not include every routable id; a request can still succeed.
- Confirm the id on https://www.prorouter.in/models and in `GET /v1/models` with your key.
- Ids are case-sensitive and may include suffixes like `-batch`, `-tee`, `-free`.

## OpenCode cannot find the provider/model

- Ensure the config file is where OpenCode reads it (see [configuration.md](configuration.md)) and that the JSON is valid: `python3 -m json.tool < opencode.json`.
- The model key in OpenCode is namespaced: pick `prorouter/<model-id>`.
- After editing config, restart OpenCode.

## `npm @ai-sdk/openai-compatible` install errors

- OpenCode installs the adapter package on demand; a registry/proxy issue can block it. Retry, or check your npm configuration (`npm config get registry`).

## Streaming stops or responses are empty

- Verify with a non-streaming call first: `verify_connection.py --chat`.
- Check per-model rate limits (429 responses include `Retry-After`); the SDK/OpenCode will retry within limits.

## Claude Code / Anthropic clients (related, not OpenCode)

```bash
export ANTHROPIC_BASE_URL="https://www.prorouter.in"
export ANTHROPIC_AUTH_TOKEN="$PROROUTER_API_KEY"
claude --model deepseek-v4.1-flash
```

The Anthropic-compatible bridge lives at the **site root** (no `/v1`), unlike the OpenAI-compatible base URL.

## Still stuck?

1. Run `verify_connection.py --chat` and note the exit code.
2. Check service health: https://www.prorouter.in/status
3. Open an issue here with the exit code and output (redact your key), or contact support: https://www.prorouter.in/contact
