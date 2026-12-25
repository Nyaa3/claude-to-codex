# Cross-host adaptation

Use this method to convert Claude Code plugins to Codex while preserving behavior. The examples below are abstracted from observed implementations. They do not identify the plugins used for learning.

## Identify the integration boundary

Trace a feature from manifest discovery through its trigger, input parsing, decision logic, state storage and output. Identify which steps depend on the host. Keep portable instructions, defaults and decisions shared. Adapt discovery, event formats, state paths and response serialization where the host contracts differ.

## Worked example

A session initializer chooses a mode from configuration, stores the mode and returns instructions to the model. A dual-host implementation can share mode selection and instruction construction. Its Claude integration may return plain context for one event and a JSON envelope for another. Its Codex integration can return an event-specific hookSpecificOutput containing hookEventName and additionalContext. Verify the documented contract for each event and version before choosing a format.

A source-only plugin can retain its decision logic and add the Codex registration and response formatter. Check the writable plugin data directory and preserve default precedence. A message printed successfully does not establish that state persisted or the model received context.

## Conversion procedure

1. Inventory manifests, skills, commands, agents, hooks, MCP configuration and referenced resources. Inspect existing integrations before rewriting.
2. Compare each feature's trigger, input, output, state, defaults and dependencies against current host documentation.
3. Preserve a working native integration. Otherwise add the smallest documented adapter around shared logic. Keep Claude support when dual-host output is requested.
4. When an equivalent event or capability is missing, evaluate alternatives and record differences in timing, automation and behavior.
5. Compare representative cases including startup, resume, explicit mode changes, missing configuration and repeated events. Record observed results separately from expectations and mark untested behavior.

## Publication rule

Describe lessons as general patterns and illustrative examples. Do not name or identify the analyzed plugin, its repository or private paths in learning notes. Keep required licenses and attribution intact when actual third-party material is reused. Use official host documentation for contract references.

## Host documentation

- [Codex packaging](https://developers.openai.com/plugins/build/plugins)
- [Codex hooks](https://developers.openai.com/docs/hooks)
- [Claude hooks](https://code.claude.com/docs/en/hooks)

Codex plugin hooks may receive CLAUDE_PLUGIN_ROOT and CLAUDE_PLUGIN_DATA compatibility aliases. Check the current documentation before treating a Claude-prefixed variable as incompatible. Static inspection alone does not establish runtime equivalence.
