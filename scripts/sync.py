"""Generate the skill, Cursor rule and AGENTS.md from CLAUDE.md (the single source).

Usage: python scripts/sync.py          # write the generated files
       python scripts/sync.py --check  # exit 1 if any generated file is stale
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DESC = ("Operating rules for agents that do real work end to end: find the real goal, "
        "search before building, decide instead of asking, prove results with evidence, "
        "fix failures at the right layer, mechanize repeated mistakes, avoid stale facts, "
        "report outcomes. Use when planning, building, shipping or reporting on any task.")


def body() -> str:
    text = (ROOT / "CLAUDE.md").read_text(encoding="utf-8")
    # drop the H1 title line; each generated file adds its own header
    return text.split("\n", 1)[1].lstrip("\n")


def targets() -> dict[Path, str]:
    b = body()
    return {
        ROOT / "skills/production-mother/SKILL.md":
            f"---\nname: production-mother\ndescription: {DESC}\nlicense: MIT\n---\n\n# Production Mother\n\n{b}",
        ROOT / ".cursor/rules/production-mother.mdc":
            f"---\ndescription: {DESC}\nalwaysApply: true\n---\n\n# Production Mother\n\n{b}",
        ROOT / "AGENTS.md":
            "# Production Mother: operating rules for coding agents\n\n"
            "<!-- generated from CLAUDE.md by scripts/sync.py; edit CLAUDE.md instead -->\n\n" + b,
    }


def main() -> int:
    check = "--check" in sys.argv
    stale = []
    for path, content in targets().items():
        if check:
            if not path.exists() or path.read_text(encoding="utf-8") != content:
                stale.append(str(path.relative_to(ROOT)))
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8", newline="\n")
    if stale:
        print("stale:", ", ".join(stale))
        return 1
    print("ok")
    return 0


if __name__ == "__main__":
    sys.exit(main())
