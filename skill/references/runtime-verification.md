# Runtime verification

Use this procedure when the user requests runtime testing or authorizes it during maintenance. Model runs can consume tokens and create session history. Use an isolated example project and state which installation route was tested.

## Test the behavior

1. Record the Codex version, installation route, and relevant source behavior. Keep source files unchanged.
2. Install the generated plugin through a local marketplace when testing plugin discovery. A copy under `.agents/skills/` tests standalone skill discovery only. Test these routes separately.
3. Run an explicit skill invocation, a natural positive prompt and a closely related negative prompt. Include representative inputs, expected outputs and observable evidence for each case. Repeat ambiguous cases when useful.
4. For workflows using agents, prefer a documented custom agent when available. Otherwise pass the complete role instructions to a general subagent. If delegation is unavailable, perform the role inline where feasible. Report which route actually ran and any loss of separate context. Do not assume a named thread proves a custom role.
5. Inspect actual tool results. A model's statement that it ran a checker or role is insufficient. Verify checker exit status and output, and correlate spawned thread IDs with role metadata when exposed. A successful spawn alone does not prove the custom role was used.
6. If command execution fails, distinguish environment failures from missing files and conversion defects. Retry after a supported environment correction if available. Keep unverified behavior marked as such.

## Evidence and reporting

Record each feature as equivalent, adapted, partial, manual, or unavailable. Separately record verification as static, runtime observed, or unverified. Equivalence requires comparison with source behavior and evidence for the relevant cases. A passing structural check is not runtime proof.

For Codex JSONL event streams, `scripts/summarize_runtime.py` provides conservative evidence summaries. A successful read-like command referencing a skill file is a signal only. Inspect its output to confirm the file was actually read. It does not prove complete workflow execution. The absence of a read event is inconclusive. If available, supply child session metadata to check the actual role. Keep logs local because they may contain private prompts and paths.

Example commands, using paths appropriate to the current installation.

    codex exec --ephemeral --json -C /path/to/example 'Use $example-skill to perform the example task.' > events.jsonl
    python3 scripts/summarize_runtime.py events.jsonl --skill example-skill

Quote prompts so the shell does not expand skill mentions. Some delegation tests require persisted sessions. Run those only with authorization and inspect only the test session's metadata. If the runtime cannot expose role metadata, report custom-role activation as unverified.

## Alternatives

Preserve inputs, outputs and decision logic in shared instructions. Document when an automatic trigger becomes an explicit invocation, when a separate agent becomes inline work, and when an external dependency is unavailable. Never silently mark an alternative as equivalent.

## Feature report template

| Source behavior | Target or alternative | Verification | Remaining difference |
| --- | --- | --- | --- |
| Automatic trigger | Explicit skill invocation | Runtime observed | Automatic selection remains unverified |
| Dedicated role | Custom agent or general subagent | Record role metadata and result | Record any missing isolation or role settings |
| Local checker | Referenced script | Record exit status and output | Mark unverified if execution failed |
