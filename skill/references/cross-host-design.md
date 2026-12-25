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
