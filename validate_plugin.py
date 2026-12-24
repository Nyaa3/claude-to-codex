#!/usr/bin/env python3
"""Statically validate a Codex compatibility-layout plugin."""
import argparse
import json
from pathlib import Path
import re
import sys

def frontmatter_fields(text):
    """Read required top-level scalar fields from conventional skill headers.

    This is a structural check, not a general YAML parser.
    """
    result = {}
    for line in text.splitlines():
        match = re.match(r"^(name|description):\s*(.*)$", line)
        if match:
            key, value = match.groups()
            if key in result:
                raise ValueError(f"duplicate {key}")
            result[key] = value.strip().strip("\"'")
    return result

NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")


def validate(root):
    errors = []

    def read_json(path):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            if not isinstance(data, dict):
                raise ValueError("expected JSON object")
            return data
        except (OSError, ValueError) as exc:
            errors.append(f"{path}: {exc}")
            return {}

    def resolve_ref(value, label):
        if not isinstance(value, str) or not value.startswith("./") or ".." in Path(value).parts:
            errors.append(f"{label}: expected a relative ./ path without ..")
            return None
        path = (root / value).resolve()
        if not path.is_relative_to(root):
            errors.append(f"{label}: path escapes plugin")
            return None
        return path

    manifest = read_json(root / ".codex-plugin/plugin.json")
    name = manifest.get("name")
    if not isinstance(name, str) or len(name) > 63 or not NAME.fullmatch(name):
        errors.append("manifest: invalid name")
    for key in ("version", "description"):
        if not isinstance(manifest.get(key), str) or not manifest[key].strip():
            errors.append(f"manifest: missing {key}")
    interface = manifest.get("interface")
    if not isinstance(interface, dict) or not isinstance(interface.get("displayName"), str) or not interface["displayName"].strip():
        errors.append("manifest: missing interface.displayName")

    paths = manifest.get("skills")
    paths = paths if isinstance(paths, list) else [paths]
    seen = set()
    for value in paths:
        folder = resolve_ref(value, "skills")
        if folder is None:
            continue
        if not folder.is_dir():
            errors.append(f"skills directory missing: {folder}")
            continue
        files = list(folder.glob("*/SKILL.md"))
        if not files:
            errors.append(f"no skills found in {folder}")
        for file in files:
            if not file.resolve().is_relative_to(root):
                errors.append(f"skill escapes plugin: {file}")
                continue
            try:
                text = file.read_text(encoding="utf-8")
                match = re.match(r"\A---\s*\n(.*?)\n---\s*(?:\n|\Z)", text, re.S)
                if not match:
                    raise ValueError("missing YAML frontmatter")
                data = frontmatter_fields(match.group(1))
                if not isinstance(data, dict):
                    raise ValueError("frontmatter must be a mapping")
                skill = data.get("name")
                if not isinstance(skill, str) or len(skill) > 63 or not NAME.fullmatch(skill):
                    raise ValueError("invalid skill name")
                if skill != file.parent.name:
                    raise ValueError("skill name differs from directory")
                if skill in seen:
                    raise ValueError("duplicate skill name")
                seen.add(skill)
                if not isinstance(data.get("description"), str) or not data["description"].strip():
                    raise ValueError("missing description")
            except (OSError, ValueError) as exc:
                errors.append(f"{file}: {exc}")

    if "mcpServers" in manifest:
        path = resolve_ref(manifest["mcpServers"], "mcpServers")
        if path is not None:
            servers = read_json(path).get("mcpServers")
            if not isinstance(servers, dict) or not servers:
                errors.append("MCP configuration needs a nonempty mcpServers object")
            else:
                for name, server in servers.items():
                    if not isinstance(server, dict):
                        errors.append(f"MCP {name}: expected object")
                    elif not any(isinstance(server.get(k), str) and server[k].strip() for k in ("command", "url")):
                        errors.append(f"MCP {name}: missing command or url")
    return errors


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plugin", type=Path)
    args = parser.parse_args()
    problems = validate(args.plugin.resolve())
    for problem in problems:
        print(f"ERROR: {problem}")
    print("Static validation failed." if problems else "Static validation passed.")
    sys.exit(bool(problems))
