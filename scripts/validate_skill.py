#!/usr/bin/env python3
"""
Validate a refactored skill against the Hermes-Agent spec.

Checks:
  - Frontmatter starts with `---` and closes with `\\n---\\n`
  - Required fields: name, description, version, author, license, metadata
  - name: 1-64 chars, lowercase + hyphens + digits only
  - description: 1-1024 chars
  - SKILL.md size: 8,000-15,000 chars (peer range)
  - Required sections: When to Use, Common Pitfalls, Verification Checklist
  - All linked references/*.md files exist

Usage:
  python scripts/validate_skill.py /path/to/SKILL.md
  python scripts/validate_skill.py .                   # auto-detect ./SKILL.md
"""
import re
import sys
import pathlib


def validate(skill_md_path: pathlib.Path) -> int:
    """Run all validations. Returns 0 if all pass, 1 if any fail."""
    if not skill_md_path.exists():
        print(f"❌ File not found: {skill_md_path}")
        return 1
    if skill_md_path.name != 'SKILL.md':
        print(f"❌ Expected SKILL.md, got: {skill_md_path.name}")
        return 1

    content = skill_md_path.read_text(encoding='utf-8')
    skill_dir = skill_md_path.parent
    errors = []

    # --- Frontmatter ---
    if not content.startswith('---'):
        errors.append("Frontmatter must start with --- (no leading whitespace)")
    if '\n---\n' not in content[:1500]:
        errors.append("Frontmatter must close with \\n---\\n")
    m = re.match(r'^---\n(.*?)\n---\n', content, re.DOTALL)
    if not m:
        errors.append("Frontmatter not parseable")
        # Can't continue without frontmatter
        for e in errors:
            print(f"❌ {e}")
        return 1
    fm = m.group(1)

    # --- Required fields ---
    for field in ['name:', 'description:', 'version:', 'author:', 'license:', 'metadata:']:
        if field not in fm:
            errors.append(f"Missing required field: {field.rstrip(':')}")

    # --- name format ---
    name_match = re.search(r'^name:\s*(.+)$', fm, re.MULTILINE)
    if name_match:
        name = name_match.group(1).strip().strip('"\'')
        if not (1 <= len(name) <= 64):
            errors.append(f"name length must be 1-64, got {len(name)}: {name!r}")
        if not re.match(r'^[a-z0-9-]+$', name):
            errors.append(f"name must be lowercase + hyphens + digits: {name!r}")
        # Check directory name matches
        if skill_dir.name != name:
            errors.append(f"Directory name {skill_dir.name!r} != name field {name!r}")

    # --- description length ---
    desc_match = re.search(r'description:\s*("""|"|\')?(.*?)(?:"""|"|\')?\s*\n(?:version|metadata|---)', fm, re.DOTALL)
    if desc_match:
        desc = desc_match.group(2).strip().strip('"\'').rstrip(',')
        if not (1 <= len(desc) <= 1024):
            errors.append(f"description length must be 1-1024, got {len(desc)}")

    # --- Size (peer range 8-15k) ---
    size = len(content)
    if size > 100_000:
        errors.append(f"File too large: {size} chars (limit 100,000)")
    if not (8_000 <= size <= 15_000):
        # Warn but don't fail — peer range is a recommendation
        print(f"⚠️  Size {size} outside peer range 8,000-15,000 (consider factoring)")

    # --- Required sections ---
    for section in ['## When to Use', '## Common Pitfalls', '## Verification Checklist']:
        if section not in content:
            errors.append(f"Missing required section: {section}")

    # --- Linked references exist ---
    ref_dir = skill_dir / 'references'
    for ref_match in re.findall(r'\[`?references/([^`\)]+)`?\]\(([^)]+)\)', content):
        name = ref_match[0]
        # Skip placeholder/template links (contain < >)
        if '<' in name or '<' in ref_match[1]:
            continue
        if not (ref_dir / name).exists():
            errors.append(f"Linked reference not found: references/{name}")

    # --- Report ---
    if errors:
        print(f"\n❌ {len(errors)} error(s) in {skill_md_path}:\n")
        for e in errors:
            print(f"  - {e}")
        return 1

    print(f"✅ {skill_md_path} passed all validations")
    print(f"   size: {size} chars (peer range 8,000-15,000)")
    print(f"   name: {name_match.group(1).strip() if name_match else '?'}")
    return 0


def main():
    if len(sys.argv) < 2:
        target = pathlib.Path.cwd() / 'SKILL.md'
    else:
        target = pathlib.Path(sys.argv[1])
        if target.is_dir():
            target = target / 'SKILL.md'
    sys.exit(validate(target))


if __name__ == '__main__':
    main()
