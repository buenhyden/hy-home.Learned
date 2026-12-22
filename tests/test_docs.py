"""Check the integrity of the repository's Markdown documents."""

import re
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
GOVERNANCE = ROOT / "docs" / "00.agent-governance"
LINK = re.compile(r"\[[^\]]+\]\(([^)\s]+)\)")
EXTERNAL = ("http://", "https://", "mailto:")
STALE = re.compile(r"docs/(prd|specs|adr|agentic|manuals)|\.\./templates/|file:///|GEMINI\.md|\.agent/")
KOREAN = re.compile(r"[\uac00-\ud7a3]")


def markdown_files() -> list[Path]:
    """Return the tracked Markdown locations, without private local notes."""
    files = [path for path in ROOT.glob("*.md") if not path.name.endswith(".local.md")]
    for folder in (".github", "TIL", "docs", "scripts", "tests"):
        files += (ROOT / folder).rglob("*.md")
    return files


def broken_links(path: Path) -> list[str]:
    """Return the relative links in a file whose target does not exist."""
    targets = [unquote(link.split("#", 1)[0]) for link in LINK.findall(path.read_text(encoding="utf-8"))]
    return [
        target
        for target in targets
        if target and not target.startswith(EXTERNAL) and not (path.parent / target).exists()
    ]


def matching_lines(files: list[Path], pattern: re.Pattern[str]) -> list[str]:
    """Return the location of every line that matches a pattern."""
    return [
        f"{path.relative_to(ROOT)}:{number}"
        for path in files
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1)
        if pattern.search(line)
    ]


def test_broken_links_reports_only_missing_targets(tmp_path: Path) -> None:
    """Report a missing file, and accept existing, external, and anchor links."""
    page = tmp_path / "page.md"
    page.write_text(
        "[ok](page.md#top) [web](https://example.com) [here](#top) [bad](missing.md)",
        encoding="utf-8",
    )

    assert broken_links(page) == ["missing.md"]


def test_markdown_links_resolve() -> None:
    """Every relative link in the repository points to an existing file."""
    broken = {str(path.relative_to(ROOT)): links for path in markdown_files() if (links := broken_links(path))}

    assert broken == {}


def test_governance_docs_are_english_only() -> None:
    """Governance documents contain no Korean text."""
    assert matching_lines(list(GOVERNANCE.rglob("*.md")), KOREAN) == []


def test_active_docs_have_no_stale_paths() -> None:
    """Entrypoints and governance documents do not name removed paths."""
    files = [ROOT / "AGENTS.md", ROOT / "CLAUDE.md", ROOT / "docs" / "README.md"]
    files += [path for path in GOVERNANCE.rglob("*.md") if path.name != "path-validation.md"]

    assert matching_lines(files, STALE) == []


def test_root_entrypoints_stay_thin() -> None:
    """Root entrypoints stay within the budgets in quality-standards.md."""
    assert len((ROOT / "AGENTS.md").read_text(encoding="utf-8").splitlines()) <= 80
    assert len((ROOT / "CLAUDE.md").read_text(encoding="utf-8").splitlines()) <= 40


def test_claude_imports_exist() -> None:
    """CLAUDE.md imports the bootstrap and the provider notes, and both exist."""
    lines = (ROOT / "CLAUDE.md").read_text(encoding="utf-8").splitlines()
    imports = {(ROOT / line[1:]).resolve() for line in lines if line.startswith("@")}

    assert {ROOT / "AGENTS.md", GOVERNANCE / "providers" / "claude.md"} <= imports
    assert all(path.exists() for path in imports)
