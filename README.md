# claude-to-codex

A Codex skill for converting local Claude Code plugins into Codex plugin folders. It includes evidence-based evaluation and guidance for improving the converter when new plugin patterns expose defects.

## Features

- Inventories manifests, commands, agents, skills, MCP configuration, hooks, and supporting files.
- Converts commands to skills and adapts reusable agent instructions.
- Creates .codex-plugin/plugin.json and maps supported MCP settings.
- Writes to a new folder and documents compatibility gaps in CONVERSION.md.
- Performs static validation and guides diagnosis and regression testing after failures.

## Installation

Clone the repository and copy the skill into your target project's skills directory. On Linux or macOS, run from the target project:

```bash
git clone https://github.com/Nyaa3/claude-to-codex.git /tmp/claude-to-codex
mkdir -p .agents/skills
cp -R /tmp/claude-to-codex/skill .agents/skills/claude-to-codex
```

On Windows, copy the repository's skill folder to .agents/skills/claude-to-codex in your project. Start a new Codex session if the skill is not listed yet.

## Usage

In Codex, provide the source plugin path:

```text
$claude-to-codex Convert ./my-claude-plugin to Codex
```

By default, the output is a sibling folder named my-claude-plugin-codex. Review CONVERSION.md for unsupported features and manual checks.

## Evaluation and validation

The skill guides Codex to diagnose failures, repair the output, and rerun checks. When maintaining the skill, changes to instructions or the validator should be backed by reproducible cases. Permanent changes require write access to the skill. The skill does not run in the background.

Run the static validator with Python 3.9 or later:

```bash
python3 .agents/skills/claude-to-codex/scripts/validate_plugin.py ./my-claude-plugin-codex
```

Static validation does not verify runtime behavior. Review the converted instructions and MCP configuration before use. Hooks and unsupported features are recorded for review.

## Structure

```text
skill/
├── SKILL.md
├── references/
│   ├── mapping.md
│   └── feedback.md
└── scripts/
    └── validate_plugin.py
```

## Licensing

Code and skill files are licensed under the [MIT License](LICENSE). The README is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See [LICENSE-DOCS.md](LICENSE-DOCS.md) for attribution guidance.
