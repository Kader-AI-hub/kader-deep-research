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
from rich.markup import escape

# The callback loader picks the FIRST BaseCallback subclass found in the
# module (alphabetical). Importing ToolCallback by name would shadow our
# class, so reference it through a module alias instead.
from kader import callbacks as _kcb
from kader.callbacks import CallbackContext

# highlight=False: rich's auto-highlighter would recolor numbers/brackets
# inside the arguments; we want them uniformly cyan.
_console = Console(highlight=False)

# Long values (file contents, prompts) are cut here so one tool call
# never floods the console.
_MAX_VALUE_LEN = 200


def _format_value(value) -> str:
    """Render one argument value as a single readable line."""
    if isinstance(value, str):
        text = value
    elif isinstance(value, list) and len(value) == 1:
        # A one-element list is usually just that value (e.g. a single
        # question) — unwrap it instead of showing ['...'].
        return _format_value(value[0])
    elif isinstance(value, (list, dict)):
        # JSON instead of Python repr: consistent quoting, and the
        # structure of nested values (e.g. choices) is preserved.
        text = json.dumps(value, ensure_ascii=False, default=str)
    else:
        text = str(value)

    # One line per argument: multi-line values (file contents) become a
    # single line with explicit break markers.
    text = " ⏎ ".join(text.splitlines())
    if len(text) > _MAX_VALUE_LEN:
        text = f"{text[:_MAX_VALUE_LEN]}… (+{len(text) - _MAX_VALUE_LEN} more chars)"
    return text


def args_presentation(args) -> str:
    """Render arguments as one `key: value` line per argument."""
    lines = []
    for key, value in args:
        # escape() keeps brackets in values from being parsed as markup,
        # while [bold] highlights the argument names.
        lines.append(
            f"[bold]{escape(str(key))}[/bold]: {escape(_format_value(value))}"
        )
    return "\n".join(lines)


class ToolLoggerCallback(_kcb.ToolCallback):
    """Print tool name and arguments before each tool call, in cyan."""

    def on_tool_before(
        self, context: CallbackContext, tool_name: str, arguments: dict
    ) -> dict:
        agent = getattr(context, "agent_name", "unknown")
        # markup=False: agent/tool names are plain, keep them literal.
        _console.print(f"[tool] {agent} -> {tool_name}", style="bold cyan", markup=False)
        if arguments:
            try:
                rendered = args_presentation(arguments.items())
            except Exception:
                rendered = escape(repr(arguments))
            _console.print(rendered, style="cyan")
        return arguments
