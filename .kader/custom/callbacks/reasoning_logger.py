"""Reasoning logger callback.

Place this file at:
  project-level:  <project>/.kader/custom/callbacks/reasoning_logger.py
  (always enabled)

Prints the model's hidden reasoning/thinking content to the console after
every LLM call, labelled with the agent that produced it (planner or any
sub-agent). Nothing is written to disk.
"""

from __future__ import annotations

from rich.console import Console

# The callback loader picks the FIRST BaseCallback subclass found in the
# module (alphabetical). Importing LLMCallback by name would shadow our
# class, so reference it through a module alias instead.
from kader import callbacks as _kcb
from kader.callbacks import CallbackContext

# highlight=False: rich's auto-highlighter would recolor numbers/brackets
# inside the reasoning text; we want it uniformly green.
_console = Console(highlight=False)


class ReasoningLoggerCallback(_kcb.LLMCallback):
    """Print reasoning_content after each LLM call, in green."""

    def on_llm_end(self, context: CallbackContext, messages: list, response):
        reasoning = getattr(response, "reasoning_content", None)
        if reasoning:
            agent = getattr(context, "agent_name", "unknown")
            # markup=False on both lines: reasoning text often contains
            # [brackets] that rich would otherwise parse as markup tags.
            _console.print(f"[reasoning] {agent}", style="bold green", markup=False)
            _console.print(reasoning, style="green", markup=False)
        return response
