# Conversion notes

## Commands and skills

Claude commands commonly use Markdown with YAML frontmatter. Extract descriptions and argument hints, preserve the task body and write valid skill frontmatter with name and description. Use lowercase hyphenated names and resolve collisions explicitly. Include namespaces when needed. Explain how user arguments are interpreted instead of leaving positional placeholders unhandled. Review shell substitutions and host-specific tool references without executing embedded commands.

Existing skills can usually retain their directory structure. Check relative links, frontmatter and host-specific metadata.

## Agents

Convert reusable role instructions into skills when appropriate. Preserve decision cases and record original model selectors, tool restrictions, delegation and isolation. A role skill does not enforce permissions. When actual subagents are required, check the target environment's documented agent configuration and use it where supported.

## MCP

Inspect .mcp.json and manifest-declared configuration. Map supported stdio and remote transports, command arguments, environment references and authentication. Verify target-version support. Do not copy literal secrets or start servers to validate configuration. Record unresolved settings.

## Packaging

Use a documented target package format. A Codex compatibility manifest can be placed at .codex-plugin/plugin.json with name, version, description, skills path and interface metadata. Reference .mcp.json only when present. Current portable packages may instead use root plugin.json with OpenAI extensions. Check official documentation for the target version. Preserve attribution and required notices.

## Compare host behavior before choosing a conversion

| Source feature | Compare with Codex | Conversion decision |
| --- | --- | --- |
| Manifest | Discovery paths, required fields and resources | Keep a valid existing Codex integration or add a documented one. |
| Skill or command | Discovery, invocation, arguments and paths | Reuse portable skills and adapt differing invocation semantics. |
| Agent | Delegation, isolation, tools, model selection and results | Use supported agent configuration when needed. Record losses from a role skill fallback. |
| Hook | Event timing, input, output, environment and trust requirements | Reuse shared logic with a host adapter where contracts differ. Document missing events and fallback timing. |
| MCP | Transport, configuration, authentication and discovery | Preserve supported settings and translate packaging as needed. |
| Host UI | Equivalent settings or UI surfaces | Keep host-only features separate and document alternatives. |

Record source evidence, target documentation, implementation, expected behavior and verification status for each feature. Classify it as preserved, adapted, partial or unavailable.

## Functional alternatives

For a session-start instruction, consider a supported session hook or an explicitly invoked skill. For commands, preserve arguments and expected results in a skill. For agents, preserve decision cases and identify lost delegation or isolation. Evaluate native alternatives before declaring a feature unavailable. Document changes in timing and automation.

## Verify the decision

Trace discovery, trigger, input, shared logic, state and output. Compare normal input, missing configuration, repeated events and host-specific options. Use isolated state for authorized runtime tests. Record tested versions and unverified cases. Static manifest validation alone does not prove parity.

## Learning publication rule

Record lessons as general patterns and anonymized examples. Do not identify the analyzed plugin, its repository or private paths in learning notes. Preserve required licenses and attribution when reusing third-party material.

## References

- [Claude feature overview](https://code.claude.com/docs/en/features-overview)
- [Claude hooks](https://code.claude.com/docs/en/hooks)
- [Codex packaging](https://developers.openai.com/plugins/build/plugins)
- [Codex hooks](https://developers.openai.com/docs/hooks)
- [OpenAI guidance for Claude plugins](https://developers.openai.com/plugins/guides/submit-claude-plugin)
