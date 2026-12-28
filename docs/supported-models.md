# Supported models

This configuration ships only model ids that ProRouter documents publicly. **The list is not exhaustive** — the live catalog contains many more models.

## Shipped in this repo

| Model id | Where documented | Notes |
| --- | --- | --- |
| `deepseek-v4.1-flash` | [OpenCode integration page](https://www.prorouter.in/integrations/opencode), [free AI router](https://www.prorouter.in/free-ai-router) | Designated free-tier model (part of the 1,000,000 shared free tokens/day) |
| `qwen3.8-27b` | [OpenCode integration page](https://www.prorouter.in/integrations/opencode), [free AI router](https://www.prorouter.in/free-ai-router) | Designated free-tier model (shared daily allowance) |
| `deepseek-v4.1-flash-1214-free` | [llms-full.txt](https://www.prorouter.in/llms-full.txt), [model directory](https://www.prorouter.in/models) | ₹1 launch offer route: 1M context, tool calling, reasoning, streaming; fair-use limits (60 RPM, 8 concurrent streams) |

## Getting the live list

```bash
curl -s https://www.prorouter.in/v1/models | python3 -m json.tool | grep '"id"'
# or, with your key and richer metadata:
curl -s -H "Authorization: Bearer $PROROUTER_API_KEY" https://www.prorouter.in/v1/models
```

Or run the bundled checker (lists what your key can see and verifies your chosen model):

```bash
python3 scripts/verify_connection.py            # model listing only
python3 scripts/verify_connection.py --chat     # listing + a real chat completion
```

## Adding a model to OpenCode

```json
"models": {
  "your-verified-model-id": { "name": "Readable Name" }
}
```

Use the id **exactly** as returned by `GET /v1/models` (case-sensitive). Capability flags (tool calling, reasoning, vision, structured outputs) vary per model route — check the [model directory](https://www.prorouter.in/models) for each model's capabilities before relying on them.

## Caveats

- Free-tier models are a designated subset; other models are metered.
- Catalog and free-tier designations change; re-run `verify_connection.py` after adding ids.
- This repository does not invent model ids. If an id stops working, verify it against the official sources above and open a correction issue.
