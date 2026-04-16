"""
spotifyhelper — CLI entry point.

Usage:
    python main.py "Add 10 energetic songs to my gym playlist"
    python main.py --interactive
"""

from __future__ import annotations

import argparse
import sys

from spotify.client import get_spotify_client
from agent.factory import create_agent


def run_once(prompt: str) -> None:
    sp = get_spotify_client()
    agent = create_agent(sp)
    print(agent.run(prompt))


def run_interactive() -> None:
    sp = get_spotify_client()
    agent = create_agent(sp)
    print("spotifyhelper interactive mode. Type 'exit' to quit.\n")
    while True:
        try:
            prompt = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break
        if prompt.lower() in {"exit", "quit", "q"}:
            break
        if not prompt:
            continue
        response = agent.run(prompt)
        print(f"\nAssistant: {response}\n")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="AI-powered Spotify playlist agent"
    )
    parser.add_argument(
        "prompt",
        nargs="?",
        help="Natural-language instruction for the agent.",
    )
    parser.add_argument(
        "--interactive", "-i",
        action="store_true",
        help="Start an interactive REPL session.",
    )
    args = parser.parse_args()

    if args.interactive:
        run_interactive()
    elif args.prompt:
        run_once(args.prompt)
    else:
        parser.print_help()
        sys.exit(1)


if __name__ == "__main__":
    main()
