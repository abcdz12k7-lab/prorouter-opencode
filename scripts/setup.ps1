# Install the ProRouter provider config for OpenCode (Windows).
# Usage: .\scripts\setup.ps1 [-DryRun] [-ConfigDir <path>]
[CmdletBinding()]
param(
    [switch]$DryRun,
    [string]$ConfigDir = (Join-Path $env:USERPROFILE ".config\opencode")
)

$ErrorActionPreference = "Stop"
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$repoDir = Split-Path -Parent $scriptDir
$sourceConfig = Join-Path $repoDir "configs\opencode.json"
$target = Join-Path $ConfigDir "opencode.json"

Write-Host "Source : $sourceConfig"
Write-Host "Target : $target"

function Invoke-Step {
    param([scriptblock]$Action, [string]$Label)
    if ($DryRun) { Write-Host "DRY-RUN: $Label" } else { & $Action }
}

if (Test-Path $target) {
    $backup = "$target.bak-$(Get-Date -Format yyyyMMddHHmmss)"
    Write-Host "Existing config found; it will be backed up to $backup"
    Invoke-Step { Copy-Item $target $backup } "backup $target"
}

Invoke-Step { New-Item -ItemType Directory -Force -Path $ConfigDir | Out-Null } "create $ConfigDir"
Invoke-Step { Copy-Item $sourceConfig $target -Force } "copy config"

Write-Host "Installed ProRouter provider config."
Write-Host ""
Write-Host "Next steps:"
Write-Host "  1. `$env:PROROUTER_API_KEY = 'pro_sk_live_your_key'   # persist via setx or your profile"
Write-Host "  2. python `"$scriptDir\verify_connection.py`" --chat"
Write-Host "  3. opencode   then pick model 'prorouter/deepseek-v4.1-flash'"
