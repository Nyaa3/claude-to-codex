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

## Compare host behavior before choosing a conversion

Use an adaptive plugin as a worked example, then verify each finding against the target host documentation and version. Do not assume a Claude feature is absent in Codex because the names differ.

| Source feature | Compare with Codex | Conversion decision |
| --- | --- | --- |
| Plugin manifest | Discovery paths, required fields, referenced resources and packaging format | Keep a valid existing Codex manifest; otherwise add the documented Codex manifest or portable package format. Preserve source metadata. |
| Skill or command | Skill discovery, invocation, argument handling and resource paths | Reuse portable skills. Adapt commands only where invocation or argument handling differs. Test representative inputs. |
| Agent | Delegation, context isolation, tools, model selection and result return | Use supported agent configuration where appropriate. A role skill preserves instructions but may lose isolation or delegation. Record the difference. |
| Hook | Event timing, input JSON, supported outputs, environment and trust requirements | Reuse shared code when contracts match. Add a small host adapter when formats differ. If no matching event exists, document a fallback and its timing. |
| MCP | Transport, server configuration, authentication, environment references and tool discovery | Preserve compatible server settings and translate packaging only as needed. Flag unsupported authentication without exposing secrets. |
| Host UI or settings | Whether the target exposes an equivalent setting or UI surface | Keep host-specific features scoped to that host. Offer a documented configuration alternative where possible. |

For each row, record source evidence, target documentation, the chosen implementation, expected behavior and verification status. Classify it as preserved, adapted, partial or unavailable. The table is a starting point, not a guarantee of support in every version.

## Learn from a working dual-host implementation

Trace one feature from manifest discovery through invocation, input parsing, shared decision logic, state storage and output. Compare that path with the source-only version. Identify the exact boundary where the hosts differ. Apply only the relevant adaptation to the next plugin.

For example, Ponytail shares its skills and mode logic while selecting host-specific state and hook output. A new plugin with only Claude hooks may need a Codex event adapter. First verify that the corresponding event exists and that the output is consumed in the same way. If it does not, retain the core logic and explicitly describe the lost automation.

## Verify the decision

Compare source and target for normal input, missing configuration, repeated events and host-specific options. Check both hosts when preserving dual-host support. Use isolated state for authorized runtime tests. When execution is unavailable, label the result as statically reviewed and list the remaining tests. Passing manifest validation alone does not prove parity.

## References

- [Claude Code feature overview](https://code.claude.com/docs/en/features-overview)
- [Claude Code hooks](https://code.claude.com/docs/en/hooks)
- [OpenAI plugin packaging](https://developers.openai.com/plugins/build/plugins)
- [OpenAI guidance for Claude plugins](https://developers.openai.com/plugins/guides/submit-claude-plugin)
