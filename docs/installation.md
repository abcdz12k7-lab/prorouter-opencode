# Installation

ProRouter works with OpenCode through its OpenAI-compatible provider adapter. You need two things: an OpenCode install and a ProRouter API key.

## 1. Get a ProRouter API key

1. Sign in at https://www.prorouter.in/ and open **Get API Key** (dashboard: `/dashboard/keys`).
2. Copy the key (shown once at creation; store it safely).

## 2. Install OpenCode

Follow the official OpenCode install instructions: https://opencode.ai/docs/

```bash
# typical install (check the official docs for the current command)
npm install -g opencode-ai
```

## 3. Set the API key environment variable

**Linux / macOS** (`~/.bashrc` or `~/.zshrc`):

```bash
export PROROUTER_API_KEY="pro_sk_live_your_key"
```

**Windows PowerShell** (persists for your user):

```powershell
setx PROROUTER_API_KEY "pro_sk_live_your_key"
# then open a new terminal so it picks up the variable
```

Never commit this value to git; keep it in your shell profile or a secret manager.

## 4. Install the ProRouter provider config

**Option A — helper scripts (recommended):**

```bash
# Linux / macOS
./scripts/setup.sh            # add --dry-run to preview
```

```powershell
# Windows
.\scripts\setup.ps1           # add -DryRun to preview
```

Both scripts back up any existing `opencode.json` before writing.

**Option B — manual copy:**

Copy [`configs/opencode.json`](../configs/opencode.json) to your OpenCode config directory (typically `~/.config/opencode/opencode.json` on Linux/macOS, `%USERPROFILE%\.config\opencode\opencode.json` on Windows), merging the `provider.prorouter` block into your existing config if you already have one.

## 5. Verify the connection

```bash
python3 scripts/verify_connection.py --chat
```

Expected output ends with `OK : ProRouter is reachable and accepted a chat completion.`

## 6. Run OpenCode

```bash
opencode
```

Select model `prorouter/deepseek-v4.1-flash` (or `prorouter/qwen3.8-27b`) and start a session.

## Next

- [Configuration reference](configuration.md)
- [Supported models](supported-models.md)
- [Troubleshooting](troubleshooting.md)
