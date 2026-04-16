"""
Agent factory — returns the correct agent based on the configured AI_PROVIDER.
"""

from __future__ import annotations

import spotipy

from config.settings import AI_PROVIDER
from agent.base_agent import BaseAgent


def create_agent(sp: spotipy.Spotify) -> BaseAgent:
    """
    Instantiate and return the appropriate agent for the configured provider.

    Usage:
        agent = create_agent(sp)
        response = agent.run("Add 5 upbeat songs to my workout playlist")
    """
    provider = AI_PROVIDER.lower()

    if provider == "anthropic":
        from agent.anthropic_agent import AnthropicAgent
        return AnthropicAgent(sp)

    if provider == "openai":
        from agent.openai_agent import OpenAIAgent
        return OpenAIAgent(sp)

    raise ValueError(
        f"Unknown AI_PROVIDER '{provider}'. Set AI_PROVIDER to 'anthropic' or 'openai'."
    )
