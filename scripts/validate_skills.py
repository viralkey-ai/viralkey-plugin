#!/usr/bin/env python3
"""Validate Viralkey plugin manifests, thin SKILL.md rules, and zero-prompt-exposure guardrails."""
# @generated AI-assisted

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAX_SKILL_LINES = 120
MAX_DESC_CHARS = 400

# Forbidden internal backend symbols / paths that must NEVER appear in the public plugin repo.
FORBIDDEN_PATTERNS = [
    r"internal/app/agent/skillpack",
    r"\bProviderPrompt\b",
    r"\bFinalPrompt\b",
    r"\brender_meme\b",
    r"\brender_hook_demo\b",
    r"\bread_project\b",
    r"\bupdate_project\b",
    r"\bcommon/meme-post/SKILL\.md\b",
    r"\bpacks/music/\b",
    r"\bpacks/marketing/\b",
]

MANIFEST_CHECKS = [
    ("plugin.json", lambda d: [d.get("version")]),
    (".claude-plugin/plugin.json", lambda d: [d.get("version")]),
    (".claude-plugin/marketplace.json", lambda d: [p.get("version") for p in d.get("plugins", [])]),
    (".codex-plugin/plugin.json", lambda d: [d.get("version")]),
    (".cursor-plugin/plugin.json", lambda d: [d.get("version")]),
    (".github/plugin/marketplace.json", lambda d: [p.get("version") for p in d.get("plugins", [])]),
    (".zcode-plugin/plugin.json", lambda d: [d.get("version")]),
]


def parse_frontmatter(text: str) -> dict[str, str]:
    m = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
    if not m:
        return {}
    fm: dict[str, str] = {}
    lines = m.group(1).splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        kv = re.match(r"^([a-zA-Z0-9_-]+):\s*(.*)$", line)
        if not kv:
            i += 1
            continue
        key, val = kv.group(1), kv.group(2).strip()
        if val in (">", "|"):
            buf = []
            i += 1
            while i < len(lines) and (lines[i].startswith("  ") or lines[i].strip() == ""):
                buf.append(lines[i].strip())
                i += 1
            fm[key] = " ".join(x for x in buf if x)
        else:
            fm[key] = val.strip('"').strip("'")
            i += 1
    return fm


def main() -> int:
    errors: list[str] = []
    version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    if not re.match(r"^\d+\.\d+\.\d+$", version):
        errors.append(f"VERSION invalid: {version!r}")

    # 1. Verify all manifests parse and match VERSION
    for rel, extractor in MANIFEST_CHECKS:
        p = ROOT / rel
        if not p.exists():
            errors.append(f"Missing manifest: {rel}")
            continue
        try:
            data = json.loads(p.read_text(encoding="utf-8"))
        except json.JSONDecodeError as e:
            errors.append(f"Invalid JSON in {rel}: {e}")
            continue
        for v in extractor(data):
            if v != version:
                errors.append(f"Version mismatch in {rel}: got {v!r}, want {version!r}")

    for mcp_rel in ("mcp.json", "mcp_config.json"):
        p = ROOT / mcp_rel
        if not p.exists():
            errors.append(f"Missing MCP config: {mcp_rel}")
        else:
            try:
                json.loads(p.read_text(encoding="utf-8"))
            except json.JSONDecodeError as e:
                errors.append(f"Invalid JSON in {mcp_rel}: {e}")
    # 2. Verify skills directory & marketplace registration match
    skills_dir = ROOT / "skills"
    skill_dirs = sorted(d for d in skills_dir.iterdir() if d.is_dir())
    if not skill_dirs:
        errors.append("No skills found under skills/")

    claude_mkt = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text(encoding="utf-8"))
    listed_skills = sorted(claude_mkt["plugins"][0].get("skills", []))
    expected_listed = sorted(f"./skills/{d.name}" for d in skill_dirs)
    if listed_skills != expected_listed:
        errors.append(f".claude-plugin/marketplace.json skills mismatch: {listed_skills} != {expected_listed}")

    for sdir in skill_dirs:
        if (sdir / "references").exists():
            for ref in sorted((sdir / "references").rglob("*")):
                if ref.is_file():
                    rel_ref = f"references/{ref.relative_to(sdir / 'references').as_posix()}"
                    if rel_ref not in (sdir / "SKILL.md").read_text(encoding="utf-8"):
                        errors.append(f"{sdir.name}/{rel_ref}: orphan reference not linked from SKILL.md")
        md = sdir / "SKILL.md"
        if not md.exists():
            errors.append(f"{sdir.name}: missing SKILL.md")
            continue
        text = md.read_text(encoding="utf-8")
        line_count = len(text.splitlines())
        if line_count > MAX_SKILL_LINES:
            errors.append(f"{sdir.name}/SKILL.md exceeds thin-shell cap ({line_count} > {MAX_SKILL_LINES} lines)")
        if "../" in text:
            errors.append(f"{sdir.name}/SKILL.md contains disallowed cross-skill '../' reference")

        fm = parse_frontmatter(text)
        if fm.get("version") != version:
            errors.append(f"{sdir.name}/SKILL.md frontmatter version={fm.get('version')!r}, want {version!r}")
        if fm.get("name") != sdir.name:
            errors.append(f"{sdir.name}/SKILL.md frontmatter name={fm.get('name')!r}, want {sdir.name!r}")
        desc = fm.get("description", "")
        if not desc or len(desc) > MAX_DESC_CHARS:
            errors.append(f"{sdir.name}/SKILL.md description missing or > {MAX_DESC_CHARS} chars ({len(desc)})")
        if "Use when:" not in desc or "NOT for:" not in desc:
            errors.append(f"{sdir.name}/SKILL.md description must include both 'Use when:' and 'NOT for:'")

    # 3. Anti-leak scan across all tracked/public text files (excluding this validator itself)
    for path in ROOT.rglob("*"):
        if not path.is_file() or ".git" in path.parts or path.name == "validate_skills.py":
            continue
        if path.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp", ".svg", ".ico"}:
            continue
        content = path.read_text(encoding="utf-8", errors="ignore")
        for pat in FORBIDDEN_PATTERNS:
            if re.search(pat, content):
                errors.append(f"Anti-leak violation in {path.relative_to(ROOT)}: matched forbidden pattern {pat}")

    if errors:
        print("VALIDATION FAILED:", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        return 1

    print(f"OK: validated {len(skill_dirs)} thin skills, {len(MANIFEST_CHECKS)} manifests (v{version}), and zero prompt leaks.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
