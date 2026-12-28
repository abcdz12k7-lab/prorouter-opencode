# Use ProRouter's Anthropic-compatible bridge with Claude Code CLI (Windows).
# Run this script, then: claude --model deepseek-v4.1-flash
$env:ANTHROPIC_BASE_URL = "https://www.prorouter.in"
$env:ANTHROPIC_AUTH_TOKEN = $env:PROROUTER_API_KEY
if ($env:ANTHROPIC_AUTH_TOKEN) {
  Write-Host "ANTHROPIC_BASE_URL=$($env:ANTHROPIC_BASE_URL)"
  Write-Host "ANTHROPIC_AUTH_TOKEN is set (hidden)"
} else {
  Write-Host "PROROUTER_API_KEY is not set - set it first." -ForegroundColor Yellow
}
