# AI Engineering Toolkit Design

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans for implementation after approval.

**Goal:** Define the smallest maintainable architecture for a cross-platform AI engineering toolkit.

**Architecture:** The toolkit will separate universal rules and workflows from platform adapters. The central library will contain verified source metadata and small reusable components; platform folders will translate those components only where the target host requires it. Project templates will distribute a selected subset, not the complete library.

**Tech Stack:** Markdown, YAML, JSON, small deterministic scripts, and existing Agent Skills formats. No application framework or runtime dependency is required for the core.

**Spec:** `../../../../Pasted text #1.txt` was supplied outside the repository. The implementation scope is the user's design brief in the current conversation.

## Global Constraints

- Work by approved phases only; do not implement the next phase automatically.
- Do not copy upstream repositories wholesale.
- Preserve source, version or commit, license, audit date, adaptations, compatibility, and maintenance state.
- General instructions must stay short and load specialized content only when relevant.
- Copilot, Claude Code, Claude web, and external tools must be clearly separated.
- Hooks must be platform-specific and opt-in.
- No commit or publication without approval.
- No dependency or external install without explaining the need.
- Every component must have a clear ownership and update path.

## File Structure

The first implementation will create only structures justified by the approved core:

```text
MANIFEST.yaml
README.md
AGENTS.md
LICENSE
docs/
  audit/
  architecture.md
  platforms/
  update/
sources/
  catalog/
  licenses/
platform/
  copilot/
  claude-code/
  claude-web/
skills/
  repository-understanding/
  issue-triage/
  implementation/
  testing/
  review/
template/
  AGENTS.md
  .github/
    copilot-instructions.md
    agents/
    prompts/
    skills/
scripts/
tests/
```

Responsibilities:

- `MANIFEST.yaml`: source truth for versions, licenses, compatibility, and component status.
- `AGENTS.md`: short universal operating rules and links to specialized guidance.
- `sources/catalog/`: machine-readable provenance for adapted components.
- `sources/licenses/`: retained upstream license notices required for redistribution.
- `docs/audit/`: source-specific audit reports.
- `docs/platforms/`: known limits and supported adapters for each host.
- `skills/`: only selected, non-duplicated skill implementations.
- `platform/`: platform-native wrappers or adapters, kept separate from universal rules.
- `template/`: the small reusable project distribution.
- `scripts/`: deterministic validation and update checks.
- `tests/`: manifest, structure, license, link, and platform-compatibility checks.

No `agents/`, `prompts/`, `hooks/`, or tool-specific directory should be created until a real component has been selected.

## Component Selection

### Universal Core

Adapt and retain only:

- A short repository-understanding workflow.
- One issue-to-implementation workflow.
- One TDD and debugging workflow.
- One code-review workflow.
- One security-review workflow.
- One frontend-design skill, based on Anthropic's `frontend-design`.
- One repository map format with optional Graphify integration.
- Minimal token and context rules.

Ponytail will remain the style for minimal code and reuse. Superpowers and Matt Pocock Skills will be references, not complete parallel workflow stacks.

### Optional Integrations

- Graphify: optional architecture graph and MCP integration.
- Headroom: optional proxy or MCP integration for measured context compression.
- Claude Code Setup: reference and update source for Claude-only recommendations.
- ECC: mined for individual verified skills or patterns; do not install the full bundle.
- Unslop: separate visual pass, under CC BY 4.0 attribution, only for UI redesign requests.
- Matt Pocock Skills: selected TDD, bug diagnosis, code review, and architecture techniques.
- Superpowers: selected planning and execution conventions.

Claude web will receive project documentation and portable instructions only. It will not claim hook, MCP, agent, or slash-command support.

## Universal and Platform-Specific Rules

Universal rules:

```text
Understand
Investigate
Plan
Implement the smallest complete solution
Run relevant verification
Review the diff
Prepare the handoff
```

Platform adapters:

| Platform | Supported components |
|---|---|
| GitHub Copilot VS Code | `.github/copilot-instructions.md`, Agent Skills, repository instructions, prompts and agents where supported |
| Copilot Coding Agent | `.github/copilot-instructions.md`, portable `AGENTS.md`, selected skills, issue and PR workflows |
| Claude Code | Claude-native skills, agents, MCP, and hooks only under explicit compatibility review |
| Claude web | Project instructions and documentation; no assumed tool or hook access |

## Token Reduction Strategy

The implementation will optimize in this order:

1. Short universal instructions.
2. One-line, task-specific skill descriptions.
3. Specialized documents loaded only for relevant tasks.
4. Repository maps and focused symbol lookups instead of broad file reads.
5. Deterministic scripts for manifests, links, licenses, and structure checks.
6. Cached Graphify and repeated-source results where the integration is installed.

Token claims will include the measurement method or be stated as design goals. The first evaluation will record input tokens, tool calls, wall time, iterations, tests, and failures.

## Maintenance Model

Each source record will contain:

- `id`
- `repository`
- `role`
- `source_commit`
- `audited_at`
- `license`
- `local_component`
- `adaptations`
- `compatibility`
- `status`
- `update_check`

Updates will be manual. A deterministic check may report upstream commits or releases, but it must not update copied components automatically.

## Implementation Plan

### Task 1: Correct and Extend the Manifest

- Fix the malformed Matt Pocock URL.
- Change the ECC URL and ID to the verified repository name.
- Replace `pending-audit` with explicit audit status only after source metadata is complete.
- Add source commit, license, audit date, compatibility, and maintenance fields.
- Add tests that reject malformed URLs and incomplete source records.

### Task 2: Establish the Universal Core

- Create a short `AGENTS.md`.
- Create the universal issue workflow in one focused document.
- Create one repository-understanding skill and one implementation skill.
- Create one TDD, debugging, review, and security entry point.
- Avoid duplicating the source methodology inside each file.

### Task 3: Add Source Provenance

- Record each approved source and license.
- Add attribution notices where upstream content is adapted.
- Check source licenses against redistribution requirements.
- Remove sources that are not selected from the active catalog.

### Task 4: Add Platform Adapters

- Create Copilot instructions and prompt entry points.
- Create Claude Code adapters only for components with verified native support.
- Create a Claude web documentation adapter.
- Document unsupported hooks and MCP assumptions explicitly.

### Task 5: Add Focused Validation

- Validate manifest schema and URLs.
- Validate required skill metadata.
- Detect duplicate instructions and unlicensed copied text.
- Validate links and relative paths.
- Provide one local command that runs the relevant core checks.

### Task 6: Build the Project Template

- Select only approved universal components.
- Add Copilot and Claude configuration without duplicating instructions.
- Exclude Graphify, Headroom, and unselected source bundles unless explicitly enabled.
- Include a placeholder for project-specific additions.

### Task 7: Prepare the Pilot Adaptation

- Inspect `interactive-comic-studio-` without overwriting existing instructions.
- Add a repository map and project-specific architecture instructions.
- Add only skills and workflows relevant to the monorepo.
- Test Copilot and Claude compatibility in the pilot.

## Review Focus

- Invalid or inaccessible source URL: the manifest check must reject it.
- Missing license notice: copied or adapted content must stop validation.
- Platform mismatch: a Claude-only hook must not appear in the universal or Copilot template.
- Duplicate skill: the reviewer must select one implementation and remove the overlap.
- Large instruction set: the template must remain smaller than the central library and prove that under a size check.
