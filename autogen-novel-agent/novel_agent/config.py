from __future__ import annotations

import os
from typing import Any


def get_llm_config(local_url: str | None = None) -> dict[str, Any]:
    base_url = local_url or os.getenv("NOVEL_AGENT_BASE_URL", "http://localhost:1234/v1")
    model_name = os.getenv("NOVEL_AGENT_MODEL", "Mistral-Nemo-Instruct-2407")
    return {
        "seed": 42,
        "temperature": 0.7,
        "timeout": 600,
        "cache_seed": None,
        "config_list": [
            {
                "model": model_name,
                "base_url": base_url,
                "api_key": os.getenv("NOVEL_AGENT_API_KEY", "not-needed"),
            }
        ],
    }
