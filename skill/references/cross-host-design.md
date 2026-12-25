# Designing a plugin for Claude Code and Codex

A plugin can target Claude Code first and still support Codex when its core behavior is independent of the host. The host integration supplies discovery, lifecycle events, configuration and response formatting. Ponytail is an example of this architecture.

## What Ponytail demonstrates

The upstream [Ponytail repository](https://github.com/DietrichGebert/ponytail) ships both .claude-plugin/plugin.json and .codex-plugin/plugin.json. Both reference shared skills and hooks/claude-codex-hooks.json. Its runtime detects Codex using PLUGIN_DATA, selects a state directory and formats hook responses for the host. Shared configuration resolves the default mode from the environment and configuration file, and shared instructions are used by activation and mode tracking. Claude-specific UI integrations remain separate. See the upstream [portability notes](https://github.com/DietrichGebert/ponytail/blob/main/docs/agent-portability.md) for its stated support boundaries.

This is evidence of intended architecture. Runtime behavior still needs verification in each supported host and version.

## Design pattern

1. Define the core behavior as host-independent instructions and functions. Keep defaults, state transitions and decision logic in one place.
2. Provide a manifest for each host. Point both manifests to shared skills and supported resources. Keep host-only metadata and UI in the corresponding adapter.
3. At the integration boundary, normalize event inputs into a common representation. Detect the host using documented signals, choose its state location and serialize results in that host's expected format. Handle missing or ambiguous signals explicitly.
4. Register lifecycle events only where the host supports their timing and output. Keep host-specific wrappers small. A variable with a Claude prefix can be a documented compatibility alias, so check host documentation before replacing it.
5. For a missing capability, identify a native alternative or explicitly document the manual fallback and lost automation. Do not claim full parity for a fallback.

A possible layout is shown below. Names are illustrative.

    .claude-plugin/plugin.json
    .codex-plugin/plugin.json
    skills/<name>/SKILL.md
    hooks/shared-events.json
    hooks/runtime.js
    hooks/core.js
    adapters/claude.js
    adapters/codex.js

## Apply the lesson to conversion

Inspect all manifests and trace their references before changing files. If a native Codex adapter already exists, preserve and validate it. If only Claude support exists, identify the shared core and add the smallest documented Codex integration needed. Preserve existing Claude support when the user wants a dual-host plugin. Avoid duplicating core logic or replacing an existing adapter without a demonstrated gap.

For each feature, record its trigger, inputs, outputs, state, defaults and dependencies. Compare the original and target behavior using representative cases, including startup, resume, explicit mode changes, subagents where supported, missing configuration and repeated events. Check manifest paths and configuration statically, then compare host-specific responses in isolated state when authorized. Record which host versions were tested and which cases remain unverified.

## Lesson from an earlier conversion

An earlier conversion of a dual-host plugin removed existing hook registration and later introduced a replacement adapter. That discarded existing host detection, default configuration handling and shared instruction filtering. Static checks of the replacement did not establish behavioral parity. The better first step was to inspect the native Codex manifest and retain the existing shared implementation. Use this scenario when evaluating future changes to the converter.

## Worked example: learn the boundary, then adapt

Ponytail's activation path provides a concrete comparison. Its manifests register the shared hook configuration. The SessionStart handler chooses a mode, stores it, builds instructions for that mode and passes the result to the host. The runtime selects Codex when PLUGIN_DATA is present (after its other host checks), and uses that directory for state. Its Codex response uses hookSpecificOutput with hookEventName and additionalContext. Its Claude branch emits plain context for SessionStart and uses the JSON envelope for SubagentStart. The shared mode logic remains in place.

This reveals two separate decisions. The mode selection and instruction construction can be reused. State location and event response formatting depend on the host. A Claude-only plugin with similar behavior can retain the first part and introduce a Codex adapter for the second. Verify the actual event contract before copying the pattern. The Codex plugin documentation also specifies compatibility aliases CLAUDE_PLUGIN_ROOT and CLAUDE_PLUGIN_DATA, so a Claude-prefixed variable alone is insufficient evidence of incompatibility.

## Apply this to a Claude-only plugin

For a hypothetical session initializer, first identify the source event, the configuration default, the state written and the context returned. Check Codex's documented SessionStart input and output and plugin data directory. Add a Codex manifest and hook registration only if needed. Route the same decision logic through a Codex response formatter. Keep the Claude registration and behavior if dual-host support is requested.

Compare startup with default settings, an explicit mode, resume and missing configuration. Check both the stored state and the context delivered to the model. An adapter that only prints a message can pass a JSON check while losing persistence or context injection. Record observed results separately from expected results. If a host cannot inject context at the same time, document the gap and evaluate a supported alternative.

## Evidence and scope

This example is a static reading of Ponytail's runtime, activation handler, shared configuration and manifests. It has not been run in both hosts as part of this evaluation. Consult [Codex packaging](https://developers.openai.com/plugins/build/plugins), [Codex hooks](https://developers.openai.com/docs/hooks) and [Claude hooks](https://code.claude.com/docs/en/hooks) for the target versions. Recheck the contracts for each conversion.
