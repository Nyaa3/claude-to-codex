#!/usr/bin/env python3
"""Summarize observable Codex JSONL evidence without storing prompt content."""
import argparse
import json
import re
from pathlib import Path


def records(path):
    with path.open(encoding="utf-8") as stream:
        for line in stream:
            try:
                value = json.loads(line)
            except json.JSONDecodeError:
                continue
            if isinstance(value, dict):
                yield value


def summarize(events, skill=None, child_metadata=(), expected_role=None):
    read = False
    spawned = set()
    completed_spawns = set()
    completed = failed = False
    for event in events:
        kind = event.get("type")
        completed |= kind == "turn.completed"
        failed |= kind == "turn.failed"
        item = event.get("item", {})
        if not isinstance(item, dict):
            continue
        if (kind == "item.completed" and item.get("type") == "command_execution"
                and item.get("exit_code") == 0 and skill):
            command = item.get("command", "")
            if (isinstance(command, str) and f"/{skill}/SKILL.md" in command
                    and re.search(r"(?<![\w-])(?:cat|sed|head|tail)\s", command)):
                read = True
        if item.get("type") == "collab_tool_call" and item.get("tool") == "spawn_agent":
            ids = item.get("receiver_thread_ids", [])
            if isinstance(ids, list):
                spawned.update(x for x in ids if isinstance(x, str))
                if item.get("status") == "completed":
                    completed_spawns.update(x for x in ids if isinstance(x, str))
    roles = set()
    for event in child_metadata:
        if event.get("type") != "session_meta":
            continue
        payload = event.get("payload", {})
        if not isinstance(payload, dict) or payload.get("id") not in completed_spawns:
            continue
        source = payload.get("source", {})
        sub = source.get("subagent", {}) if isinstance(source, dict) else {}
        spawn = sub.get("thread_spawn", {}) if isinstance(sub, dict) else {}
        role = spawn.get("agent_role") if isinstance(spawn, dict) else None
        role = role or payload.get("agent_role")
        if isinstance(role, str):
            roles.add(role)
    return {
        "turn": "failed" if failed else "completed" if completed else "inconclusive",
        "skill_read_evidence": ("observed" if read else "inconclusive") if skill else "not-requested",
        "spawn": "completed" if completed_spawns else "observed" if spawned else "inconclusive",
        "custom_role": ("observed" if expected_role in roles else "inconclusive")
        if expected_role else "not-requested",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("events", type=Path)
    parser.add_argument("--skill")
    parser.add_argument("--child-metadata", type=Path, action="append", default=[])
    parser.add_argument("--expected-role")
    args = parser.parse_args()
    metadata = (event for path in args.child_metadata for event in records(path))
    print(json.dumps(summarize(records(args.events), args.skill, metadata, args.expected_role), indent=2))


if __name__ == "__main__":
    main()
