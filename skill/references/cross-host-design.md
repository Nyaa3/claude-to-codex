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

## Shared workflows with host-specific instructions

A portable skill can define a workflow's intent, prerequisites, steps and completion criteria. Keep host tool names and lifecycle details in separate reference files. The main skill can direct the agent to read the reference for its current host. Verify how the host discovers and invokes skills before relying on this entry point.

A plugin may ship separate manifests while sharing the same skill tree. Inspect each manifest independently. One host may register a startup hook that loads an introductory skill while another relies on native skill discovery or a different bootstrap mechanism. An empty hook declaration is meaningful only in the context of that host's discovery rules. Do not copy startup hooks automatically.

When a workflow needs delegation, map capabilities rather than tool names. Compare context inheritance, task dispatch, result delivery, follow-up and available model selection. Describe supported host operations in the host reference. Use an explicit sequential workflow when delegation is unavailable or the user chooses it, and document the loss of isolated review. Respect the current session's permissions and actual tool availability.

For a multi-step workflow, preserve handoffs between design, planning, execution and review. Carry the plan path, constraints, progress and review findings across each handoff. Check that references resolve on both hosts and that the fallback maintains the required completion checks. A shared skill file alone does not guarantee identical automatic invocation.

Evaluate representative cases for each host, including a simple request, a multi-step plan, unavailable delegation and a review requiring revision. Check expected inputs and outputs at each handoff. Record what was observed and what remains untested. Keep examples anonymous in public learning notes.

## Generate host-specific skills from a common source

When one shared skill file cannot express both hosts' contracts, consider a canonical template and a small declarative configuration per host. Keep workflow decisions in the template. Put output paths, supported frontmatter fields, tool vocabulary, resource paths, optional metadata and unsupported sections in the host configuration.

Generate each host's files from the same source. For example, preserve the workflow's review criteria while replacing a host-specific delegation instruction with the target's documented dispatch and result collection steps. Where delegation is unavailable, select an explicit sequential path and record the lost isolation. Avoid blind text substitution when the underlying behavior differs.

Define field handling explicitly. An allowlist can retain only supported metadata, with target-specific additions generated separately. Validate field lengths and required values against current documentation. Rewrite resource paths to the installed runtime root and verify every referenced asset exists. Keep source and generated outputs distinguishable so edits are made in the canonical source.

Test the generator against each host configuration. Check valid frontmatter, unresolved placeholders, broken references, output freshness and host-specific terms that should have been adapted. Inspect representative workflow outputs and exercise the documented installation path when authorized. Report support as verified, experimental or instructions-only according to actual evidence.

Keep installation scope explicit. A target-specific installation should avoid changing another host's files. Record the chosen destination and version so later updates refresh the intended installation. Check existing user-owned files before replacing anything. A plugin installer for one host can be a separate entry point from the generated skills for another host.
