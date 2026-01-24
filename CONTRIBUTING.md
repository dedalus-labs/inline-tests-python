# Contributing to inline-tests

Thanks for your interest in contributing! This guide will help you get started.

## Quick Links

| Resource | Description |
|----------|-------------|
| [SECURITY.md](SECURITY.md) | Reporting vulnerabilities |
| [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) | Community standards |
| [SUPPORT.md](SUPPORT.md) | Getting help |

## AI Assistance Disclosure

> **If you use AI assistance to contribute, we encourage you to disclose this in your PR.**

This includes:

- Code generation (Copilot, Claude, ChatGPT, Cursor, etc.)
- AI-assisted debugging or refactoring
- AI-generated documentation or comments

**Example disclosures:**

> This PR was written primarily with Claude Code assistance.
> I used ChatGPT to understand the pytest plugin API but wrote the code myself.
> Copilot suggested the decorator pattern.

**Why we ask for this:**

- Maintainers calibrate review depth based on authorship
- AI-generated code often has subtle bugs
- Contributors should understand and be able to explain their code

Trivial autocomplete (single keywords, short phrases) doesn't need disclosure.

**We expect contributors to understand the code they submit.** If you can't answer questions about your PR, we may ask you to rework it.

## Development Setup

```bash
# Clone your fork
git clone https://github.com/YOUR-USERNAME/inline-tests.git
cd inline-tests

# Install uv if you don't have it
curl -LsSf https://astral.sh/uv/install.sh | sh

# Install dependencies
uv sync

# Run checks
uv run ruff check src tests   # Lint
uv run ruff format src tests  # Format
uv run ty check src           # Type check
uv run pytest                 # Test

# Preview docs
uv sync --group docs
uv run mkdocs serve           # localhost:8000
```

## Making Changes

### Before You Start

- Check existing issues and PRs to avoid duplicate work
- For large changes, open an issue first to discuss the approach

### Code Standards

All code must:

- Pass `uv run ruff check src tests`
- Pass `uv run ruff format --check src tests`
- Pass `uv run ty check src`
- Pass `uv run pytest`
- Include tests for new functionality
- Have type annotations
- **Update docs if behavior changes** (see `docs/`)

### Commit Messages

We use [Conventional Commits](https://conventionalcommits.org) for automated changelog generation and semantic versioning via [release-please](https://github.com/googleapis/release-please).

**Format:**

```
<type>(<scope>): <description>

[optional body]

[optional footer]
```

**Examples:**

```
feat(decorator): add timeout parameter to @test

Allow tests to specify maximum execution time.

Closes #42
```

```
fix(plugin): handle async test collection correctly

Properly yield from _genfunctions for parametrized async tests.
```

```
feat(cli)!: rename command from itest to inline-test

BREAKING CHANGE: Users must update scripts using the old command name.
```

**Commit Types:**

| Type | Description | Triggers Release |
|------|-------------|------------------|
| `feat` | New feature | Minor version bump |
| `fix` | Bug fix | Patch version bump |
| `docs` | Documentation only | No release |
| `style` | Code style (formatting) | No release |
| `refactor` | Code refactoring | No release |
| `perf` | Performance improvement | Patch version bump |
| `test` | Adding/updating tests | No release |
| `build` | Build system changes | No release |
| `ci` | CI configuration | No release |
| `chore` | Maintenance tasks | No release |

**Breaking Changes:**

Add `!` after type/scope: `feat(api)!: remove deprecated parameter`

Or include footer: `BREAKING CHANGE: description of what breaks`

**Scopes (optional):**

- `decorator` - @test/@it decorators
- `plugin` - pytest plugin hooks
- `cli` - itest command
- `types` - type definitions

### Pull Requests

1. **Create a branch** from `main`: `git checkout -b feat/your-feature`
2. **Make your changes** with tests
3. **Run the full test suite**: `uv run pytest`
4. **Push and open a PR** against `main`
5. **Fill out the PR template** completely
6. **Address review feedback** promptly

PRs are squash-merged. Your commits will be combined into one. **Only the PR title needs to follow conventional commits**—the maintainer will ensure it's correct before merging.

## Trunk-Based Development

All development happens on `main`. There's no `dev` or `staging` branch—PRs go directly to `main`.

**Tips:**

- **Short-lived branches**: Aim to merge within days, not weeks
- **Small PRs are better**: Easier to review, faster to merge
- **`main` is always shippable**: Don't merge broken code

## What to Contribute

### Good First Issues

Look for issues labeled `good first issue`. These are scoped, documented, and great for newcomers.

### Areas Needing Help

- **Documentation**: Improve docstrings, add examples
- **Testing**: Increase coverage, add edge cases
- **Performance**: Profile and optimize AST scanning

### Not Accepted

- Breaking API changes without discussion
- Dependencies that duplicate stdlib functionality
- Code that doesn't pass linters
- PRs without tests

## Code Review

All PRs require at least one maintainer approval. Reviews focus on:

- **Correctness**: Does it work? Are edge cases handled?
- **Style**: Does it follow the conventions?
- **Tests**: Is coverage adequate?
- **Types**: Are annotations correct?

Be patient—if your PR sits for >1 week, ping in the PR comments.

## License

By contributing, you agree that your contributions will be licensed under the MIT License.
