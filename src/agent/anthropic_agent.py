"""
Anthropic (Claude) implementation of BaseAgent.
Uses the Anthropic SDK's native tool-use format.
"""

from __future__ import annotations

from typing import Any

import anthropic
import spotipy

from agent.base_agent import BaseAgent
from tools.definitions import TOOLS
from config.settings import AI_MODEL, ANTHROPIC_API_KEY

SYSTEM_PROMPT = """You are a helpful Spotify playlist assistant.
You have access to tools that let you read and edit the user's Spotify playlists.
When the user asks you to do something with their playlists, use the available tools
to complete the task step by step. Be concise in your final response.
"""


def _convert_tools(tools: list[dict]) -> list[dict]:
    """Convert generic tool schema to Anthropic's expected format."""
    return [
        {
            "name": t["name"],
            "description": t["description"],
            "input_schema": t["parameters"],
        }
        for t in tools
    ]


class AnthropicAgent(BaseAgent):
    def __init__(self, sp: spotipy.Spotify) -> None:
        super().__init__(sp)
        self.client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)
        self.tools = _convert_tools(TOOLS)

    def _build_initial_messages(self, prompt: str) -> list[dict]:
        return [{"role": "user", "content": prompt}]

    def _call_model(self, messages: list[dict]) -> anthropic.types.Message:
        return self.client.messages.create(
            model=AI_MODEL,
            max_tokens=4096,
            system=SYSTEM_PROMPT,
            tools=self.tools,
            messages=messages,
        )

    def _is_final_response(self, response: anthropic.types.Message) -> bool:
        return response.stop_reason == "end_turn"

    def _extract_text(self, response: anthropic.types.Message) -> str:
        for block in response.content:
            if hasattr(block, "text"):
                return block.text
        return ""

    def _extract_tool_calls(self, response: anthropic.types.Message) -> list[dict[str, Any]]:
        calls = []
        for block in response.content:
            if block.type == "tool_use":
                calls.append({"id": block.id, "name": block.name, "input": block.input})
        return calls

    def _append_assistant_turn(
        self, messages: list[dict], response: anthropic.types.Message
    ) -> list[dict]:
        return messages + [{"role": "assistant", "content": response.content}]

    def _append_tool_result(
        self, messages: list[dict], call: dict[str, Any], result: str
    ) -> list[dict]:
        return messages + [
            {
                "role": "user",
                "content": [
                    {
                        "type": "tool_result",
                        "tool_use_id": call["id"],
                        "content": result,
                    }
                ],
            }
        ]
