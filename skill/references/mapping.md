# Conversion notes

## Commands and skills

Claude commands commonly use Markdown with YAML frontmatter. Extract description and argument hints, preserve the task body, and write valid skill frontmatter with name and description. Use lowercase hyphenated names and resolve collisions explicitly. For namespaced commands, include the namespace in the skill name when needed. Explain how user-provided arguments should be interpreted instead of leaving $ARGUMENTS or positional placeholders unhandled. Review shell substitutions and references to Claude-specific tools; do not execute embedded commands during migration.

Existing skills can usually retain their directory structure. Check relative links and frontmatter. Review Claude-specific metadata and behavior before carrying it over.

## Agents

Convert role instructions into standalone skills, with a description that identifies when to use the role. Remove unsupported model selectors, tool allowlists and delegation directives from active instructions only after recording the original constraints and consequences in the report. Do not imply that prose enforces permissions. If a requested workflow requires actual subagents, identify the target Codex environment and use its documented custom-agent format separately.

## MCP

Inspect .mcp.json and manifest-declared MCP configuration paths or inline declarations. Map supported stdio servers using command, args and env, and supported remote servers using url and transport settings. Verify target-version support for transport types, headers and authentication. Keep environment references as references where supported. Do not copy literal secrets into output. Mark unresolved credentials and unsupported settings in the report. Do not start servers to validate configuration.

## Packaging

Use the Codex compatibility layout with .codex-plugin/plugin.json, skills/ and optional .mcp.json. Example manifest:

```json
{
  "name": "example-plugin",
  "version": "1.0.0",
  "description": "Reusable example workflows.",
  "skills": "./skills/",
  "mcpServers": "./.mcp.json",
  "interface": {
    "displayName": "Example Plugin",
    "shortDescription": "Reusable example workflows",
    "longDescription": "Reusable example workflows converted from Claude Code.",
    "developerName": "Example"
  }
}
```

Omit mcpServers if no MCP configuration is produced. Preserve source attribution when known. Inventory hooks, scripts, settings and external dependencies. Do not automatically activate lifecycle hooks or execute code. Record unsupported features and suggested manual migration steps.

## Functional alternatives

Map each source capability to a Codex implementation before choosing what to omit. Check the target version's documentation for lifecycle events, input and output schemas, working directories and environment variables. A similarly named event may have different timing.

For a session-start instruction, consider a supported session hook or an explicitly invoked skill. For a command, preserve arguments and expected results in a skill. For an agent, preserve its decision cases and identify any lost delegation or isolation. For MCP, preserve supported transport and configuration semantics.

Record the chosen alternative and its trade-offs. When automation becomes manual, state the invocation needed. Verify representative cases against the source and record untested cases in CONVERSION.md.
