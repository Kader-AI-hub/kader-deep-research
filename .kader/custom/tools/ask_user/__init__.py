"""Ask-the-user custom tool.

Place this directory at:
  project-level:  <project>/.kader/custom/tools/ask_user/     (always enabled)
  user-level:     ~/.kader/custom/tools/ask_user/             (enable in settings.json)

The agent.json sibling file controls which agents receive the tool.
"""

from __future__ import annotations

import asyncio
from typing import Any

from kader.tools.base import BaseTool, ParameterSchema, ToolCategory

_MAX_RETRIES = 3


def _as_str_list(value: Any) -> list[str]:
    if isinstance(value, str):
        return [value]
    if isinstance(value, (list, tuple)):
        return [str(v) for v in value]
    return [str(value)]


def _normalize_choices(choices: Any) -> list[list[str]]:
    """Index-align the optional choices array with questions."""
    if not isinstance(choices, (list, tuple)):
        return []
    normalized: list[list[str]] = []
    for item in choices:
        if isinstance(item, (list, tuple)):
            normalized.append([str(c) for c in item])
        elif item is None:
            normalized.append([])
        else:
            normalized.append([str(item)])
    return normalized


class AskUserTool(BaseTool[str]):
    """Ask the user clarification questions and return their answers."""

    def __init__(self) -> None:
        super().__init__(
            name="ask_user",
            description=(
                "Ask the user one or more clarification questions and return "
                "their answers. Use BEFORE researching or answering when: "
                "the request is ambiguous or could mean several different "
                "things (e.g. a term with meanings in different domains — "
                "'what's transformers' could mean the ML architecture, the "
                "Hugging Face library, or an electrical device), the "
                "request is missing key info (scope, audience, depth), or "
                "sources contradict and only the user can decide. When a "
                "query has multiple plausible readings, ask which one they "
                "mean instead of answering all of them. Batch related "
                "questions in one call. Do not ask what you could answer "
                "with research yourself."
            ),
            parameters=[
                ParameterSchema(
                    name="questions",
                    type="array",
                    description=(
                        "List of question strings to ask the user in order"
                    ),
                    required=True,
                ),
                ParameterSchema(
                    name="choices",
                    type="array",
                    description=(
                        "Optional, index-aligned with questions: for each "
                        "question, a list of allowed answer options (e.g. "
                        "[['short','detailed']]). Omit or leave an entry "
                        "empty for free-text answers."
                    ),
                    required=False,
                ),
            ],
            category=ToolCategory.UTILITY,
        )

    def _ask_one(self, index: int, question: str, options: list[str]) -> str | None:
        """Ask a single question; returns the answer or None on EOF/abort."""
        header = f"\n[Q{index}] {question}"
        if options:
            option_lines = "\n".join(
                f"  {i}. {opt}" for i, opt in enumerate(options, 1)
            )
            header += f"\n{option_lines}"
        try:
            answer = input(header + "\n\n> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            return None
        if not options:
            return answer

        for _ in range(_MAX_RETRIES - 1):
            if answer:
                lowered = answer.lower()
                if lowered in (o.lower() for o in options):
                    return answer
                # accept the option number as a convenience
                if lowered.isdigit() and 1 <= int(lowered) <= len(options):
                    return options[int(lowered) - 1]
            try:
                answer = input(
                    "\n   Please answer with one of the numbers above"
                    " (or type an option verbatim)\n> "
                ).strip()
            except (EOFError, KeyboardInterrupt):
                print()
                return None
        return answer  # exhausted retries: accept whatever was typed

    def execute(self, questions: Any, choices: Any = None) -> str:
        questions_list = _as_str_list(questions)
        if not questions_list:
            return "Error: no questions provided."

        option_lists = _normalize_choices(choices)
        answers: list[str] = []
        unanswered: list[str] = []

        for i, question in enumerate(questions_list, 1):
            options = option_lists[i - 1] if i - 1 < len(option_lists) else []
            answer = self._ask_one(i, question, options)
            if answer is None:
                unanswered.append(question)
                continue
            answers.append(f"{i}. Q: {question}\n   A: {answer}")

        lines = ["User answers:"]
        if not answers:
            lines.append("")
            lines.append("(none)")
        for answer in answers:
            lines.append("")
            lines.append(answer)
        if unanswered:
            lines.append("")
            lines.append(
                "Unanswered (no input available — non-interactive run?): "
                + "; ".join(unanswered)
            )
        return "\n".join(lines)

    async def aexecute(self, questions: Any, choices: Any = None) -> str:
        return await asyncio.to_thread(self.execute, questions, choices)

    def get_interruption_message(self, **kwargs: Any) -> str:
        questions = _as_str_list(kwargs.get("questions") or [])
        preview = questions[0][:80] if questions else "(no questions)"
        return f"ask the user ({len(questions)} question(s)): {preview}"
