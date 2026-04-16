"""
OpenAI (GPT) implementation of BaseAgent.
Uses the OpenAI SDK's function-calling format.
"""

from __future__ import annotations

import json
from typing import Any

import openai
import spotipy

from agent.base_agent import BaseAgent
from tools.definitions import TOOLS
from config.settings import AI_MODEL, OPENAI_API_KEY

SYSTEM_PROMPT = """You are a helpful Spotify playlist assistant.
You have access to tools that let you read and edit the user's Spotify playlists.
When the user asks you to do something with their playlists, use the available tools
to complete the task step by step. Be concise in your final response.
"""


def _convert_tools(tools: list[dict]) -> list[dict]:
    """Convert generic tool schema to OpenAI's function format."""
    return [
        {
            "type": "function",
            "function": {
                "name": t["name"],
                "description": t["description"],
                "parameters": t["parameters"],
            },
        }
        for t in tools
    ]


class OpenAIAgent(BaseAgent):
    def __init__(self, sp: spotipy.Spotify) -> None:
        super().__init__(sp)
        self.client = openai.OpenAI(api_key=OPENAI_API_KEY)
        self.tools = _convert_tools(TOOLS)

    def _build_initial_messages(self, prompt: str) -> list[dict]:
        return [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": prompt},
        ]

    def _call_model(self, messages: list[dict]) -> Any:
        return self.client.chat.completions.create(
            model=AI_MODEL,
            tools=self.tools,
            messages=messages,
        )

    def _is_final_response(self, response: Any) -> bool:
        return response.choices[0].finish_reason != "tool_calls"

    def _extract_text(self, response: Any) -> str:
        return response.choices[0].message.content or ""

    def _extract_tool_calls(self, response: Any) -> list[dict[str, Any]]:
        calls = []
        tool_calls = response.choices[0].message.tool_calls or []
        for tc in tool_calls:
            calls.append({
                "id": tc.id,
                "name": tc.function.name,
                "input": json.loads(tc.function.arguments),
            })
        return calls

    def _append_assistant_turn(self, messages: list[dict], response: Any) -> list[dict]:
        return messages + [response.choices[0].message]

    def _append_tool_result(
        self, messages: list[dict], call: dict[str, Any], result: str
    ) -> list[dict]:
        return messages + [
            {
                "role": "tool",
                "tool_call_id": call["id"],
                "content": result,
            }
        ]
