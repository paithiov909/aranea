## Project

Aranea is a Node.js CLI that provides an interactive R console backed by WebR.

## Task records

- GitHub Issue is the source of truth for task scope, status, and handoff.
- Put changed files, checks run, observed results, and remaining risks in the Issue or pull request.
- Current documentation describes the current state. Do not append task history or duplicate Issue results.

## Technical constraints

- Use TypeScript and ESM.
- Do not add native Node.js addons or dependencies that require local compilation.

## Working style

- Inspect the current repository before editing.
- For uncertain WebR behavior, inspect the installed package source and type definitions instead of guessing.
- Prefer small, reviewable changes.
- State assumptions and remaining limitations in the final report.
