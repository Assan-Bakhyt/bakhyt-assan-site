#!/usr/bin/env python3
"""Turn a Claude Code session log (.jsonl) into a readable Markdown transcript (TSIS T7).

Usage:
    python tools/export_transcript.py <session.jsonl> docs/ai-transcripts/<name>.md

What goes in: every prompt the student typed (verbatim) and every visible answer of the
assistant (verbatim), in time order, with the Almaty time. Each tool call becomes one line
(tool name + its short description), so the reader sees what the agent did without the raw
output. What is left out: hidden system notes, tool output, the agent's private reasoning,
and side agents. Pasted images are shown as "[image]".

Privacy: teachers' names from the pasted course list are removed, and every email
address except the student's public one is replaced by
"[email removed]" (the log also holds the account email and addresses from the pasted
checklist). Run privacy_scan.py on the result before committing it.
"""
import json
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

PUBLIC_EMAIL = "asanbahit@gmail.com"
ALMATY = timezone(timedelta(hours=5))
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
HIDDEN = re.compile(r"<(system-reminder|ide_selection|ide_opened_file|command-[a-z-]+|local-command-[a-z-]+)>.*?</\1>", re.S)


TEACHER = re.compile(r"(преподавател[ьи]:\s*)(.*?)(?=[A-Z]{3,4}\d{4}|\n|$)")


def clean(text):
    """Remove hidden notes, private emails and other people's names from a piece of text."""
    text = HIDDEN.sub("", text)
    # the pasted course list named the teachers; other people's names are not published
    text = TEACHER.sub(r"\1[name removed] ", text)
    return EMAIL.sub(lambda m: m.group(0) if m.group(0).lower() == PUBLIC_EMAIL else "[email removed]", text).strip()


def when(entry):
    stamp = entry.get("timestamp")
    if not stamp:
        return ""
    t = datetime.fromisoformat(stamp.replace("Z", "+00:00")).astimezone(ALMATY)
    return t.strftime("%Y-%m-%d %H:%M")


def fence(text):
    """Wrap verbatim text in a code fence that cannot be closed by the text itself."""
    ticks = "```"
    while ticks in text:
        ticks += "`"
    return f"{ticks}text\n{text}\n{ticks}"


def main():
    if len(sys.argv) != 3:
        print(__doc__)
        sys.exit(2)
    src, out = Path(sys.argv[1]), Path(sys.argv[2])
    parts, prompts = [], 0
    pending_tools = []          # tool calls are collected and printed as one compact list
    questions = set()           # ids of AskUserQuestion calls: their results are the student's answers

    def flush_tools():
        if pending_tools:
            parts.append("*Agent actions:*\n\n" + "\n".join(f"- {t}" for t in pending_tools) + "\n")
            pending_tools.clear()

    for line in src.read_text(encoding="utf-8").splitlines():
        entry = json.loads(line)
        if entry.get("isSidechain") or entry.get("isMeta"):
            continue
        content = (entry.get("message") or {}).get("content")
        if entry.get("type") == "user":
            blocks = [content] if isinstance(content, str) else content or []
            texts, images = [], 0
            for b in blocks:
                if isinstance(b, str):
                    texts.append(b)
                elif b.get("type") == "text":
                    texts.append(b["text"])
                elif b.get("type") == "image":
                    images += 1
                elif b.get("type") == "tool_result" and b.get("tool_use_id") in questions:
                    answer = b.get("content")
                    answer = answer if isinstance(answer, str) else " ".join(
                        x.get("text", "") for x in answer or [] if isinstance(x, dict))
                    flush_tools()
                    parts.append(f"**Student's answer in the question dialog ({when(entry)}):**\n\n"
                                 f"{fence(clean(answer))}\n")
            text = clean("\n".join(texts))
            if not text and not images:
                continue                              # a tool result, not a prompt
            if text.startswith("This session is being continued from a previous conversation"):
                flush_tools()
                parts.append(f"---\n\n*[{when(entry)}] The conversation was long, so Claude Code "
                             "compacted the earlier part into a summary here (not a student prompt).*\n")
                continue
            flush_tools()
            prompts += 1
            img = f"\n\n*[{images} image(s) attached]*" if images else ""
            parts.append(f"---\n\n## Prompt {prompts} · {when(entry)} (student)\n\n{fence(text) if text else ''}{img}\n")
        elif entry.get("type") == "assistant":
            for b in content or []:
                if b.get("type") == "text" and clean(b["text"]):
                    flush_tools()
                    parts.append(f"**Claude ({when(entry)}):**\n\n{clean(b['text'])}\n")
                elif b.get("type") == "tool_use":
                    args = b.get("input") or {}
                    if b.get("name") == "AskUserQuestion":
                        questions.add(b.get("id"))
                        asked = "; ".join(q.get("question", "") for q in args.get("questions", []))
                        pending_tools.append(f"`AskUserQuestion` — {clean(asked)[:300]}")
                        continue
                    label = args.get("description") or args.get("file_path") or args.get("pattern") \
                        or args.get("skill") or args.get("query") or ""
                    pending_tools.append(f"`{b.get('name')}` — {clean(str(label))[:140]}")
    flush_tools()
    head = (f"# AI transcript — Claude Code session\n\n"
            f"- Source: Claude Code session log `{src.name}` (VS Code extension), model Claude Opus 5.5\n"
            f"- Student prompts: {prompts}. Times are Asia/Almaty (UTC+5).\n"
            f"- Verbatim prompts and answers; tool output, hidden system notes and the model's private\n"
            f"  reasoning are not included; emails other than the public one are removed.\n")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(head + "\n" + "\n".join(parts), encoding="utf-8", newline="\n")
    print(f"{out}: {prompts} prompts")


if __name__ == "__main__":
    main()
