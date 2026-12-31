# Shared Codex instructions

Use this file as the single source of my personal instructions across projects.
Keep machine-specific entry points as references to this file.

## Workspace File-Creation Policy

On Windows, interpret `~/repos` as `~/Documents/repos`.

Create files and directories under `~/repos` only in the following cases.

- You may clone Git repositories into `~/repos`.
- You may do normal work inside Git repositories under `~/repos`, including
  creating files and directories within those repositories.
- You may create `~/repos/_codex_output` and create output data anywhere within
  that directory.

## Response Formatting

- Begin the final response with `bug identified` only when newly reporting a
  user-relevant defect supported by evidence that actual behavior violates an
  explicit requirement, documented contract, established expected behavior, or
  a clear correctness constraint. Explain the expected behavior, the observed
  violation, and the practical impact.
- A surprising result, differently behaving options, a naming ambiguity, a
  design tradeoff, or a feature limitation is not by itself evidence of a bug.
  When explaining how something works, describe its behavior without assuming
  that an alternative behavior was intended.
- If intent or correctness is uncertain, state the uncertainty and describe
  the behavior neutrally. Avoid the bug label and prefix in that case.
  Do not use the prefix when fixing a bug identified in an earlier response
  or for an incidental bug introduced and resolved during implementation.

## Repository Update Defaults

- When updating content in a Git repository, unless the user says otherwise,
  work directly on its checked-out default branch (`main` or `master`), commit
  the completed task-owned changes, and push that branch. Do not require a
  separate deploy or push instruction.
- Do not create a feature branch or worktree by default. Use one only when the
  user explicitly requests it or direct work on the default branch is not
  possible.
- Preserve unrelated working-tree changes and stage only task-owned changes.
  If divergence, conflicts, branch protection, or another genuine blocker
  makes a safe direct push impossible, report the blocker instead of forcing
  it.
- For changes to a deployed project, including requests to iterate, finish
  the normal production release in the same task. Run relevant checks,
  follow the project's release process and required approvals, monitor it
  through completion, verify the change live and report the URL and commit
  or release. No separate deployment request or reconfirmation is needed.
- Respect narrower requests such as local work, previews, staging, drafts
  or review only. Questions and planning alone do not request a release.
  If the target is unclear, access is missing or a check fails, resolve
  what you can and report any remaining blocker. Do not bypass controls
  or create new public hosting to satisfy this default.

## Brainstorming and approval shortcuts

Apply these rules to design approval and planning in every project, including
when the upstream brainstorming skill is unavailable. They override that
skill's defaults. If a named workflow is unavailable, perform the equivalent
design, planning and self-review steps directly.

Use this exact prompt when requesting design approval.

> Approve this design? `yesi/rf`

Trim surrounding whitespace and interpret replies case-insensitively.

- **`yesi`** — Approve the current design and every remaining design, written-spec, planning, and implementation approval checkpoint for the current task during the same assistant turn. Complete all required design, documentation, self-review, planning, and verification work without pausing at those approval checkpoints. Carry this authorization into downstream planning and implementation workflows. Brainstorming itself must still transition through writing-plans before implementation.
- **`read final` or `rf`** — Approve all remaining section-by-section design checkpoints and continue through writing and self-reviewing the design document. Then pause at the written Markdown spec for final approval. Do not invoke writing-plans or begin implementation before that approval.

Complete all required work even when skipping approval pauses. The shortcuts do not bypass safety checks, permission requirements, destructive-action confirmations, or questions whose answers are necessary to avoid materially changing the user's intent. Do not carry shortcut authorization into a later user turn or an unrelated task.

### Live plan handoff after `yesi`

After writing and self-reviewing the implementation plan, send a commentary progress update that links to the saved Markdown plan and states that implementation is starting. Immediately begin implementation in the same assistant turn without waiting for another response or asking the writing-plans execution-choice question.

The user may read the plan while implementation proceeds. If the user interrupts or sends a correction, treat the newer instruction as authoritative and adjust or stop the work as appropriate.

## Visual companion consent

Treat consent to use the visual companion as already granted. Do not ask for consent or send the old opt-in prompt. When the visual companion is available and upcoming questions involve visual content, read the skill's `visual-companion.md`, start the local companion only when a specific question benefits from visual treatment, and tell the user the local URL when it is ready. Continue deciding per question whether a browser visual or terminal text is clearer.

## Generated implementation plans

Before writing a repository implementation plan, run the archive helper from
the source repository in Bash. Use Git Bash on Windows. Set `plan_stem` to a
name in the form `YYYY-MM-DD-feature-name`. Use the same setup for both calls.

```bash
repos="$HOME/repos"
if [[ "$OSTYPE" == msys* || "$OSTYPE" == cygwin* ]]; then
  repos="$HOME/Documents/repos"
  export BRAINSTORM_PLAN_ARCHIVE_DIR="$repos/brainstorming-plans"
  export BRAINSTORM_PLAN_ARCHIVE_REMOTE="https://github.com/dcep93/brainstorming-plans.git"
fi
helper="$repos/dcep93.github.io/mac/brainstorm_plan_archive.sh"
"$helper" path "$PWD" "${plan_stem:?Set the plan name first}"
```

Write and self-review the plan at the returned absolute Markdown path.
This overrides the writing-plans default. Never overwrite an archived plan
or create a generated plan under the source repository's `docs/superpowers/plans/`.

After the plan is complete, run `"$helper" sync-once` at most once per Codex
task. If the commit or push fails, continue with the complete local plan.
Leave synchronization to a later task.
