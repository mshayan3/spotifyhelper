"""
Abstract base class for the AI agent.
Subclass this for each AI provider (Anthropic, OpenAI, etc.).
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any

import spotipy

from tools.executor import execute_tool
from config.settings import MAX_AGENT_ITERATIONS, VERBOSE


class BaseAgent(ABC):
    """
    Runs an agentic loop:
      1. Send user prompt + tools to the LLM.
      2. If the model calls a tool → execute it → feed result back.
      3. Repeat until the model returns a plain text response or
         MAX_AGENT_ITERATIONS is reached.
    """

    def __init__(self, sp: spotipy.Spotify) -> None:
        self.sp = sp
        self.max_iterations = MAX_AGENT_ITERATIONS
        self.verbose = VERBOSE

    def run(self, prompt: str) -> str:
        """
        Entry point. Takes a natural-language prompt and returns the
        final agent response after executing any required tool calls.
        """
        self._log(f"[agent] Starting with prompt: {prompt}")
        messages = self._build_initial_messages(prompt)

        for iteration in range(self.max_iterations):
            self._log(f"[agent] Iteration {iteration + 1}")
            response = self._call_model(messages)

            if self._is_final_response(response):
                return self._extract_text(response)

            tool_calls = self._extract_tool_calls(response)
            self._log(f"[agent] Tool calls: {[tc['name'] for tc in tool_calls]}")

            # Append the model's response turn
            messages = self._append_assistant_turn(messages, response)

            # Execute each tool and append results
            for call in tool_calls:
                result = execute_tool(self.sp, call["name"], call["input"])
                self._log(f"[agent] Tool result for {call['name']}: {result[:200]}")
                messages = self._append_tool_result(messages, call, result)

        return "Agent reached maximum iterations without a final answer."

    def _log(self, msg: str) -> None:
        if self.verbose:
            print(msg)

    # ── Abstract interface ────────────────────────────────────────────────────

    @abstractmethod
    def _build_initial_messages(self, prompt: str) -> Any:
        """Build the initial message list/dict for the provider."""

    @abstractmethod
    def _call_model(self, messages: Any) -> Any:
        """Call the LLM and return the raw response object."""

    @abstractmethod
    def _is_final_response(self, response: Any) -> bool:
        """Return True when the model has no more tool calls to make."""

    @abstractmethod
    def _extract_text(self, response: Any) -> str:
        """Extract the final text content from a finished response."""

    @abstractmethod
    def _extract_tool_calls(self, response: Any) -> list[dict[str, Any]]:
        """
        Return a list of dicts with keys:
          - id (str): unique call id
          - name (str): tool name
          - input (dict): tool arguments
        """

    @abstractmethod
    def _append_assistant_turn(self, messages: Any, response: Any) -> Any:
        """Append the assistant's response to the message history."""

    @abstractmethod
    def _append_tool_result(
        self, messages: Any, call: dict[str, Any], result: str
    ) -> Any:
        """Append a tool result to the message history."""
