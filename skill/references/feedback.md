# Evaluation and improvement

Use this guide when validation fails, a component cannot be mapped, or the user asks to improve the converter.

## Diagnose

Compare the source component, intended behavior, generated files and validator output. Distinguish a conversion defect from an unsupported target feature, missing dependency, or limitation of the static validator. Record the component, observed failure, expected behavior and evidence without storing secrets or private source content.

## Repair and verify

Fix the smallest relevant part of the generated plugin. Rerun the static validator and inspect the affected behavior against the source. If a check cannot establish equivalence, report the uncertainty and a concrete manual check. Stop when checks pass or further progress requires missing information, runtime access or a decision. Do not repeatedly retry an unchanged failure.

## Improve the skill

When maintaining the skill, generalize only a demonstrated, reusable failure. Update the relevant mapping, instruction or validator and add a small synthetic regression case in a temporary workspace or a maintained test when useful. Verify that the case reproduces the issue before the fix and passes afterward, and rerun existing relevant checks. Retain changes only when they improve results without breaking supported cases.

Avoid accumulating plugin-specific exceptions. For an isolated unsupported feature, document the limitation in the conversion report. Do not automatically publish changes, install dependencies, run source code or contact external services as part of evaluation. Report skill changes and remaining gaps to the user.

## Runtime findings

Separate installation, discovery, invocation, resource execution and delegation results. A successful response can coexist with failed tool calls. Record each failure and its evidence. When a custom role is not confirmed, try the documented general-subagent or inline alternative and report the difference. See [runtime verification](runtime-verification.md).

Add synthetic regression cases for failed commands and missing role metadata. Never promote a feature to equivalent solely because a model said it succeeded.

## When a runtime test cannot start

Separate package validation, skill selection, resource execution and workflow results. A completed model turn can contain failed commands. If a command never started, record the result as an environment failure or unknown cause, and leave the affected workflow unverified.

Use this sequence for plugin evaluation.

1. Check manifest paths, skill references and expected files statically.
2. Compare the expected workflow with the source and record missing behavior.
3. Review the test event results and identify the first failed stage. Keep environment failures separate from plugin defects.
4. Test independent, harmless examples where available. Record the host version and which installation route was used.
5. Resume workflow verification when a working execution environment is available. Record observed results and remaining uncertainty.

A similar public report can establish that a symptom has been reported elsewhere. It does not establish a shared root cause. Avoid claiming a fix or full equivalence without a successful relevant test. Keep private paths and account details out of public learning notes.
