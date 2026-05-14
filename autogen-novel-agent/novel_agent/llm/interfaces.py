from __future__ import annotations

from dataclasses import dataclass


@dataclass
class LLMClient:
    name: str = "base"

    def generate(self, prompt: str) -> str:
        raise NotImplementedError


@dataclass
class StubLLMClient(LLMClient):
    name: str = "stub"

    def generate(self, prompt: str) -> str:
        return prompt
