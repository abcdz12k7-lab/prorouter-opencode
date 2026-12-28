"""Validate the shipped OpenCode configuration files."""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIGS = [ROOT / "configs" / "opencode.json", ROOT / "configs" / "opencode.example.json"]

DOCUMENTED_MODELS = {"deepseek-v4.1-flash", "qwen3.8-27b", "deepseek-v4.1-flash-1214-free"}


def _load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def test_configs_are_valid_json_with_schema():
    for path in CONFIGS:
        data = _load(path)
        assert data["$schema"] == "https://opencode.ai/config.json", path.name
        provider = data["provider"]["prorouter"]
        assert provider["npm"] == "@ai-sdk/openai-compatible"
        assert provider["name"] == "ProRouter"
        assert provider["options"]["baseURL"] == "https://www.prorouter.in/v1"


def test_api_key_comes_from_environment_not_literal():
    for path in CONFIGS:
        raw = path.read_text(encoding="utf-8")
        assert "{env:PROROUTER_API_KEY}" in raw, path.name
        # no literal secrets in configs
        assert not re.search(r"pro_sk_live_[A-Za-z0-9]+", raw)


def test_only_documented_model_ids_are_shipped():
    for path in CONFIGS:
        models = _load(path)["provider"]["prorouter"]["models"]
        unknown = set(models) - DOCUMENTED_MODELS
        assert not unknown, f"{path.name} ships model ids not documented by ProRouter: {unknown}"
        assert models, path.name
        for model_id, meta in models.items():
            assert isinstance(meta.get("name"), str) and meta["name"], model_id


def test_main_config_has_at_least_the_two_free_models():
    models = set(_load(CONFIGS[0])["provider"]["prorouter"]["models"])
    assert {"deepseek-v4.1-flash", "qwen3.8-27b"} <= models
