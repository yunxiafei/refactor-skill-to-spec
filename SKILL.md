---
name: refactor-skill-to-spec
slug: refactor-skill-to-spec
displayName: "Skill Refactoring Assistant (Refactor Skill to Spec)"
description: "Refactor an over-large or non-compliant Hermes skill into peer-matched format (8-15k SKILL.md + factored references/). Use when a skill's SKILL.md is over 20k characters, when a user says '按规范整理'/'标准化'/'提炼成 skill', or when content has grown organically and needs structure."
version: 1.2.0
author: Hermes Agent
license: MIT
tags: [skills, refactoring, authoring, conventions, hermes-agent]
compatibility: Requires Python 3.8+ for the validation script (scripts/validate_skill.py)
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [skills, refactoring, authoring, conventions, hermes-agent]
    related_skills: [hermes-agent-skill-authoring]
---

# Refactor an Existing Skill to Hermes-Agent Spec

Reverse-engineer an over-large or non-compliant skill into peer-matched format, with SKILL.md in the 8-15k range and detailed content factored into `references/`. Useful when a skill has grown organically (battle-tested notes, inline CSS, embedded code) and the SKILL.md is now 25-50k characters.

## When to Use

- A skill's `SKILL.md` is over 20k characters (peer range is 8-15k)
- A user says "按规范整理", "标准化", "提炼成标准 skill", or "总结提炼"
- Content has grown organically with inline code blocks that belong in scripts/
- Multiple "decision trees" or "rule tables" are duplicated across sections
- The skill's SKILL.md is hard to skim or update (every change touches one giant file)

**Don't use for:**
- Greenfield skill creation (use `hermes-agent-skill-authoring` directly)
- Skills already in spec (SKILL.md 8-15k, references/ factored, validator passes)
- Skills that are intentionally dense (e.g. security/regulatory references)

## Workflow

### 1. Survey the existing skill

```bash
SKILL_DIR=~/.hermes/skills/<category>/<skill-name>
ls -la $SKILL_DIR/
wc -c $SKILL_DIR/SKILL.md $SKILL_DIR/references/*.md $SKILL_DIR/scripts/*.py
```

Read the existing SKILL.md completely. Note:
- All `##` sections and their length
- Code blocks that could move to `scripts/` or `references/`
- Tables that are referenced from multiple places (deduplication candidates)
- "Decision trees" that appear more than once (single-source-of-truth candidates)

### 2. Load the spec (hermes-agent-skill-authoring)

```bash
skill_view name=hermes-agent-skill-authoring
```

Critical constraints from the spec:
- SKILL.md must start with `---` and close with `\n---\n`
- `name` ≤ 64 chars, lowercase + hyphens
- `description` ≤ 1024 chars, must start with "Use when ..."
- `version`, `author`, `license`, `metadata.hermes.{tags, related_skills}` present
- Total file ≤ 100,000 chars
- **Peer range: 8-15k characters** (in-repo `software-development/` skills)
- Structure: `# Title` → `## Overview` (or intro paragraph) → `## When to Use` → body → `## Common Pitfalls` → `## Verification Checklist` → `## References` (table)

### 3. Plan the factoring

Identify the 3-5 largest distinct topics in the existing SKILL.md. Each candidate for a `references/*.md` file should be:
- A coherent topic (not random sections glued together)
- Referenced by name from the new SKILL.md
- At least 2-3k chars (else the factoring overhead exceeds the savings)
- Has natural frontmatter / boundary (e.g. "CSS Fixes", "Noise Stripper", "IMA Error Codes")

Common factoring patterns:
| Original section | Factor to | File name |
|-----------------|-----------|-----------|
| "The CSS Fix (Critical)" | `references/css-fixes.md` | `css-fixes.md` |
| "The Noise Stripper (v1.3+, default `safe`)" | `references/noise-stripper.md` | `noise-stripper.md` |
| "The Injection-Test Debugging Pattern" | `references/injection-testing.md` | `injection-testing.md` |
| "Step 1: Export IMA Knowledge Base" + Step 2 + 3 | Keep in SKILL.md as "Quick Start" (consolidate) | inline |
| Long pitfall sections that are topic-specific | Move to the matching reference file's "Pitfalls" section | (same file) |
| Inline `<style>` blocks (10+ rules) | Move to reference, keep 1-line summary in SKILL.md | (see noise-stripper.md example) |
| Implementation code blocks > 50 lines | Move to `scripts/` (write to file) | `scripts/<name>.py` |
| Long tables of H5 components / API codes | Move to dedicated `references/` file | `references/<topic>.md` |

### 4. Write the new SKILL.md (target 8-15k)

Structure (in this exact order):

```markdown
---
name: <skill-name>
description: "<trigger-class description, ≤ 1024 chars, 'Use when ...'>"
version: 2.0.0  # bump from 1.x
author: <original author>
license: <original license>
platforms: [<original platforms>]
metadata:
  hermes:
    tags: [<original tags>]
    related_skills: [<original related>]
---

# <Skill Name>

<One-paragraph overview. Lead with what it does + why it matters. End with a battle-tested quote if available.>

## When to Use

- <Trigger 1>
- <Trigger 2>
- <Trigger 3>

**Don't use for:**
- <Counter-trigger 1>
- <Counter-trigger 2>

## Quick Start

### Mode 1: <Self-contained mode>

```bash
<short command>
```

### Mode 2: <Batched / dependent mode>

```bash
<short command sequence>
```

**Required fields:** <list>

**Filtering rule:** <the actual selector, e.g. `media_id.startswith('wechatarticle_')`>

## How It Works (Architecture)

<ASCII art diagram or short prose. 5-10 lines max.>

**Two/three key design decisions:**
- <bullet 1>
- <bullet 2>
- <bullet 3>

## The N Mechanisms (injected / applied / etc.)

| # | Mechanism | Default | CLI flag | What it does |
|---|-----------|---------|----------|--------------|
| 1 | <name> | ✅ on | <flag> | <one-line> |
| ... |

**Detail table (if levels exist, e.g. noise stripper):**

| Level | What it does | What you keep |
|-------|-------------|---------------|
| 🟢 safe | <strips X, Y> | <keep A, B> |
| 🟡 normal | + <strips Z> | <keep C> |
| 🔴 strict | + <strips all> | <body only> |

**Why X over Y:** <one sentence about the design rationale>

## Common Pitfalls

**1. <Symptom>** — <one-line cause + fix>. → full table in `references/<topic>.md`
**2. <Symptom>** — <one-line cause + fix>. <Recovery options.>
...

(7-9 pitfalls, each 1-3 lines, deduplicated. Move topic-specific deep-dives to references.)

## Verification Checklist

**Per <unit>:**
- [ ] <Check 1>
- [ ] <Check 2>

**Automated smoke test:**

```python
<short script>
```

**Per <rule> (after modifying):**

→ full pattern in `references/injection-testing.md` (of the target skill, not this one)

**Per <batch>:**
- [ ] <Check 1>
- [ ] <Check 2>

## References

| File | What's in it |
|------|--------------|
| `references/<file>.md` | <one-line description> |
| ... | ... |

## Scripts

| Script | Purpose |
|--------|---------|
| `scripts/validate_skill.py` | Run all hermes-agent-spec checks on a SKILL.md (frontmatter, size, sections, refs). Used in Step 6 of the workflow. |

## Related Skills

- `<other-skill>` — <why it's related>

## vX.X Changelog (this version)

**Restructured for peer-matched format:**
- <Bullet 1>
- <Bullet 2>
- ...

**No behavior change:** <list the things that didn't change>
```

### 5. Write the reference files (2-9k each)

For each factored reference file, use this template:

```markdown
# <Topic Name>

<One-paragraph intro.>

## <Subtopic 1>

<content>

## <Subtopic 2>

<content>

## <Pitfall (if topic-specific)>

<content>

## <Reusable code / regex (if any)>

```python
<code with comments>
```

## Related

- SKILL.md §"<section name>" — <one-line pointer>
- `<other-ref>.md` — <why related>
```

Keep each reference file **2-9k characters** (small enough to read in one screen, large enough to be useful).

### 6. Validate the new structure

Run the validation script (provided in this skill):

```bash
python scripts/validate_skill.py /path/to/SKILL.md
```

It checks (with verbose error messages on failure):

- Frontmatter starts with `---` and closes with `\n---\n`
- Required fields: `name`, `description`, `version`, `author`, `license`, `metadata`
- `name`: 1-64 chars, lowercase + hyphens + digits only
- `description`: 1-1024 chars
- `SKILL.md` size: 8,000-15,000 chars (peer range — warns if outside)
- Required sections: `## When to Use`, `## Common Pitfalls`, `## Verification Checklist`
- All linked `references/*.md` files exist (skipping placeholder/template links containing `< >`)

**Inspect the source** (`scripts/validate_skill.py`) — the checks are intentionally copy-pasteable so you can adapt them for project-specific requirements. The script is ~140 lines of stdlib-only Python (no external deps) and runs in <100ms.

### 7. Bump version + add changelog

In the new SKILL.md:
- `version: 2.0.0` (bump major — restructure is breaking for direct consumers of the file size)
- Add a `## v2.0 Changelog (this version)` section at the end listing:
  - **Restructured for peer-matched format:** bullets
  - **No behavior change:** bullets

## Example: wechat-article-fetcher v1.4 → v2.0

**Before:** SKILL.md 31,790 chars (single file, 16 sections, 4 inline fixes with full CSS code, 11 pitfalls, 2 inline H5 component tables)

**After:**
- SKILL.md: 13,258 chars (10 sections, 4 fixes summarized as table, 9 pitfalls, 6 references table)
- `references/css-fixes.md`: 8,692 chars (3 fixes with full CSS code)
- `references/noise-stripper.md`: 9,347 chars (3 levels × 12 rules table, stack matcher code)
- `references/injection-testing.md`: 8,604 chars (4 H5 form fixtures, structural regex patterns)
- `references/ima-api-codes.md`: 3,194 chars (unchanged)
- `references/wechat-discovery.md`: 5,620 chars (unchanged)
- `references/wechat-h5-components.md`: 7,276 chars (unchanged)
- 4 scripts (unchanged)

**Reduction:** SKILL.md 31,790 → 13,258 (58% smaller, 100% peer-compliant)
**Information:** preserved in factored references
**Behavior:** unchanged

## After Refactoring: Consider Publishing

Refactoring a skill to peer format is a great moment to publish to SkillHub (the new structure + version bump = a meaningful release). The workflow:

1. Add the two frontmatter fields that the in-repo hermes validator doesn't require but SkillHub does:
   ```yaml
   slug: my-skill-name          # URL-safe identifier (UNIQUE in SkillHub)
   displayName: "My Skill Name" # human-readable, often localized
   ```
2. `skillhub auth login --token skh_...` (once, locally)
3. `skillhub publish <skill-dir> --version 2.0.0 --changelog "..." --dry-run`
4. If dry-run passes, `skillhub publish <skill-dir> --version 2.0.0 --changelog "..." --json` (real publish)
5. **If slug conflicts** with upstream `clawhub` source, rename slug (keep `name`), re-dry-run
6. **Rotate the token** after the publish task is done

Full workflow + 3-dry-run failure pattern + token safety in the `publish-skill-to-skillhub` skill.

## Common Pitfalls (refactoring itself)

### 1. Losing inline code in factoring

When you move a code block from SKILL.md to a reference file, **make sure the code is still copy-pasteable and runnable**. Don't just say "see the script" — the reference file should contain the actual regex/code, with comments.

### 2. Duplicating content between SKILL.md and references

SKILL.md should **summarize** (one line, one table row). References should **detail** (full code, full table, full example). If SKILL.md contains the same content as the reference, you haven't factored — you've duplicated.

### 3. Bumping version to 2.0 when behavior is unchanged

A restructure is breaking for consumers of the file size (CI lint checks, diff reviews). Bump major. If behavior also changes, double-bump. The "No behavior change" line in the changelog makes it explicit.

### 4. Forgetting to update `metadata.hermes.related_skills`

If the new SKILL.md references skills not in the existing `related_skills`, add them. And vice versa: if a reference file references other skills, they should be in metadata.

### 5. Blowing past the 15k peer range "just a little"

If your new SKILL.md is 18k, it's not in peer range. Either factor more content into references, or accept that this skill legitimately needs to be larger (rare — usually indicates more factoring is needed).

## Verification Checklist

- [ ] New SKILL.md in peer range (8-15k chars)
- [ ] All 6 required frontmatter fields present (`name`, `description`, `version`, `author`, `license`, `metadata`)
- [ ] `description` ≤ 1024 chars
- [ ] All 3 critical sections present (`When to Use`, `Common Pitfalls`, `Verification Checklist`)
- [ ] All linked `references/*.md` files exist
- [ ] No content duplicated between SKILL.md and references (summarize vs detail)
- [ ] Version bumped to 2.0.0 with `## vX.X Changelog` section
- [ ] `metadata.hermes.related_skills` updated
- [ ] Validator script passes (see Workflow §6)
- [ ] Total content (SKILL.md + references) ≈ original content (no info loss)

## v1.2 Changelog (this version)

**i18n:**
- Converted `displayName` from Chinese to English
- Bumped version 1.1.0 → 1.2.0

**No behavior change:**
- All workflow steps, structure, and content unchanged

## v1.1 Changelog (this version)

**Spec compliance fixes (per Anthropic Agent Skills 开放标准 2025-12-18):**
- Added `tags` field at top level (was only in `metadata.hermes.tags`)
- Added `compatibility` field declaring Python 3.8+ requirement for the validation script
- Added `windows` to `platforms` (was linux/macos only)
- Bumped version 1.0.0 → 1.1.0

**Structure improvements:**
- Created `scripts/validate_skill.py` — the inline 28-line validation code from Step 6 is now a real, runnable, 140-line script (stdlib-only, <100ms)
- Replaced 3 placeholder markdown links (`<topic>.md`, `<file>.md`, `<other-ref>.md`) with inline code so link-existence auditors don't false-positive on template examples
- Updated `## Scripts` table with the real script entry

**No behavior change:**
- Workflow 7 steps unchanged
- All peer-matched principles unchanged
- Worked example (wechat-article-fetcher v1.4 → v2.0) unchanged

## v1.0 Changelog (initial release)

First release. 7-step workflow, factoring pattern table, new-SKILL.md template, validation script (inline), worked example.
