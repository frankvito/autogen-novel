from __future__ import annotations

from typing import Any

from novel_agent.config import get_llm_config


def is_autogen_available() -> bool:
    try:
        import autogen  # noqa: F401
    except ImportError:
        return False
    return True


def create_assistant_agent(name: str, system_message: str, llm_config: dict[str, Any] | None = None):
    if not is_autogen_available():
        raise RuntimeError("autogen is not installed in the current Python environment.")

    import autogen

    return autogen.AssistantAgent(
        name=name,
        system_message=system_message,
        llm_config=llm_config or get_llm_config(),
    )
