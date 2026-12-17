# Toolkit Architecture

## Universal Core

The Universal Core contains the rules and workflows shared by every supported agent:

- Repository understanding
- Issue triage and implementation
- Test-driven development
- Debugging and refactoring
- Code review and security review
- Frontend design
- Repository mapping

The core must remain small. Specialized topics are separate files loaded only when relevant.

## Platform Adapters

Platform adapters translate or configure the Universal Core for a specific host:

- GitHub Copilot VS Code
- GitHub Copilot Coding Agent
- Claude Code
- Claude web

No Claude-specific hook or command is assumed to work in Copilot. No Copilot configuration is assumed to work in Claude. External tools such as Graphify and Headroom are optional integrations, not core dependencies.

## Source Library

`MANIFEST.yaml` is the source catalog. It records repository, commit, audit date, license, compatibility, role, and maintenance status.

Adapted source material must retain its license and attribution. An upstream repository is not copied wholesale.

## Project Template

The later project template will contain only selected universal rules and verified platform adapters. It must not distribute the complete source library or every optional integration.

