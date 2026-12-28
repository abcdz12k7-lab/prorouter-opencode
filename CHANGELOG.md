# Changelog

All notable changes to this repository are documented here.

## [Unreleased]

## [1.0.0] - 2026-12-28

### Added

- Initial release: OpenCode provider configuration for ProRouter using the
  official `@ai-sdk/openai-compatible` adapter and `https://www.prorouter.in/v1`.
- `configs/opencode.json` (full) and `configs/opencode.example.json`
  (template), shipping only officially documented model ids.
- Cross-platform setup scripts (`setup.sh`, `setup.ps1`) with dry-run mode and
  automatic backup of existing configs.
- `scripts/verify_connection.py` (stdlib only) with distinct exit codes for
  missing key, network failure, auth rejection, and unlisted model.
- Docs: installation (Windows/Linux/macOS), configuration reference,
  supported models, troubleshooting (including the Claude Code bridge).
- Examples: minimal config and Claude Code environment snippets.
- 9 offline tests plus shell/PowerShell syntax checks in CI.
