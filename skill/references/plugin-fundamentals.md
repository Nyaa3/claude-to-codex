# Plugin fundamentals and adaptive design

## Platform contracts

Claude Code plugins bundle components through .claude-plugin/plugin.json and directory conventions. Skills contain SKILL.md instructions and optional resources. Commands can provide explicit entry points. Subagents have their own definitions and may use host-specific model and tool settings. Hooks run at lifecycle events. MCP connects external tools. Check the current manifest reference for supported fields and path rules.

Codex plugins package skills and MCP connections. Current packaging documentation describes a root plugin.json with OpenAI extensions for portable packages. The .codex-plugin/plugin.json layout remains a compatibility option. Check the target version before selecting a format. Codex skills can be invoked explicitly or selected by the model. Custom agents use separate TOML configuration in supported local projects. Hook support depends on the event and execution surface.

## Compare by behavior

| Component | Compare | Adaptation |
| --- | --- | --- |
| Manifest | Discovery, identity, paths, version | Keep separate host manifests when needed and share portable resources. |
| Skill or command | Trigger, arguments, metadata, output | Keep workflow instructions and adapt invocation and unsupported fields. |
| Agent | Context, dispatch, model, result | Map to supported custom agents or pass role instructions to a general subagent. Document inline fallback. |
| Hook | Event, timing, input, output, repeat behavior | Reuse common logic with a host-specific adapter only where contracts match. |
| MCP | Transport, arguments, environment references, authentication | Map supported configuration and document missing settings. Never invent credentials. |
| Resources | Installed root, relative references, writable state | Resolve resources from the installed location and preserve state defaults. |

## Adaptive patterns

### Shared instructions with separate manifests

Inspect both manifests and follow their references. If both point to a working shared skill tree, preserve it. Keep host-specific entry points small. A manifest alone does not prove discovery or equivalent behavior. Compare the same task on each host.

### Generated host variants

If metadata or tool vocabulary differs substantially, use one canonical template and per-host configuration. Generate each host's files, validate required fields and check unresolved placeholders. Change the template rather than generated files. Preserve existing generated output until the replacement passes checks.

### Shared logic with event adapters

Keep decisions and defaults in shared code. Parse each host's event input and format its output separately. Test startup, resume, repeated events and missing configuration. An event with the same name may have different timing or output requirements.

### Large catalogs

Discover canonical skill directories, check name collisions and index supporting resources. Choose links only when the target installation supports them. Otherwise copy the complete required directory. Verify the installed copy outside the source checkout.

## Conversion exercise

For a hypothetical planning workflow, keep its plan format and review criteria shared. On each host, map how the user invokes planning, how a reviewer receives the plan and how findings return. If delegation is unavailable, run the review inline and record the loss of separate context. Test an ordinary plan, a revision and a missing-agent case.

Record source behavior, target behavior, evidence and remaining differences. Separate static inspection from runtime observations. Do not call a feature equivalent until the relevant behavior has been compared. Research examples here are generalized and do not establish that every feature ran on both hosts.

## Official references

- [Claude plugin manifest](https://code.claude.com/docs/en/plugins-reference)
- [Claude skills](https://code.claude.com/docs/en/skills)
- [Claude subagents](https://code.claude.com/docs/en/sub-agents)
- [Claude hooks](https://code.claude.com/docs/en/hooks)
- [Claude MCP](https://code.claude.com/docs/en/mcp)
- [Codex packaging](https://developers.openai.com/plugins/build/plugins)
- [Codex skills](https://developers.openai.com/codex/skills)
- [Codex subagents](https://developers.openai.com/codex/subagents)
- [Codex hooks](https://developers.openai.com/codex/hooks)
- [Codex MCP](https://developers.openai.com/codex/mcp)
