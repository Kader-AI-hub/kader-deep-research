"""Tool-call logger callback.

Place this file at:
  project-level:  <project>/.kader/custom/callbacks/tool_logger.py
  (always enabled)

Prints the agent, tool name and arguments before every tool call, in
cyan. Nothing is written to disk; arguments are returned unchanged.
"""

from __future__ import annotations

import json

from rich.console import Console

# The callback loader picks the FIRST BaseCallback subclass found in the
# module (alphabetical). Importing ToolCallback by name would shadow our
# class, so reference it through a module alias instead.
from kader import callbacks as _kcb
from kader.callbacks import CallbackContext

# highlight=False: rich's auto-highlighter would recolor numbers/brackets
# inside the arguments; we want them uniformly cyan.
_console = Console(highlight=False)


class ToolLoggerCallback(_kcb.ToolCallback):
    """Print tool name and arguments before each tool call, in cyan."""

    def on_tool_before(
        self, context: CallbackContext, tool_name: str, arguments: dict
    ) -> dict:
        agent = getattr(context, "agent_name", "unknown")
        # markup=False: arguments often contain [brackets] that rich would
        # otherwise parse as markup tags.
        _console.print(f"[tool] {agent} -> {tool_name}", style="bold cyan", markup=False)
        if arguments:
            try:
                rendered = json.dumps(
                    arguments, indent=2, ensure_ascii=False, default=str
                )
            except Exception:
                rendered = repr(arguments)
            _console.print(rendered, style="cyan", markup=False)
        return arguments
