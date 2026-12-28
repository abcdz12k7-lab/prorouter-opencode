#!/usr/bin/env bash
# Use ProRouter's Anthropic-compatible bridge with Claude Code CLI.
# Source this file, then run: claude --model deepseek-v4.1-flash
export ANTHROPIC_BASE_URL="https://www.prorouter.in"
export ANTHROPIC_AUTH_TOKEN="$PROROUTER_API_KEY"
echo "ANTHROPIC_BASE_URL=$ANTHROPIC_BASE_URL"
echo "ANTHROPIC_AUTH_TOKEN is ${ANTHROPIC_AUTH_TOKEN:+set (hidden)}${ANTHROPIC_AUTH_TOKEN:-MISSING}"
