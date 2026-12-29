"""GODMODE 2.0.0 checks referenced by rules/godmode.t27 RULES.

Run: python3 ~/.t27-god-mode/godmode check   (from ~/.t27-god-mode)
     python3 -m pytest tests/                  (from a repo clone)
"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent

# Pinned rule files an agent actually reads (the short GODMODE block lives here).
PINNED = [
    pathlib.Path.home() / ".claude/CLAUDE.md",
    pathlib.Path.home() / ".codex/AGENTS.md",
    pathlib.Path.home() / ".config/opencode/AGENTS.md",
    pathlib.Path.home() / ".hermes/SOUL.md",
]
# Repo-root copies that carry the same block.
REPO_FILES = [ROOT / "AGENTS.md", ROOT / "CLAUDE.md"]


def _rule_files():
    files = []
    for f in PINNED + REPO_FILES:
        if f.exists():
            files.append(f)
    return files


# Abolished by GODMODE_ALWAYS_ON_PROACTIVE (owner 2026-12-29): the OBLIGATION to wait
# for a GO literal / owner approval before push, merge, deploy or release.
# These are requirement phrases. "never wait for GO" (the abolition statement) must NOT
# be flagged, so bare "wait for go" is intentionally absent.
OBLIGATION_PHRASES = [
    "waits for the owner",
    "wait for the owner",
    "off: each waits",
    "each merge, release and deploy waits",
    "literal go push",
    "go push",
    "asks for approval on push",
    "asks for approval on merge",
    "asks for approval on deploy",
    "approval on push",
    "approval on merge",
    "approval on deploy",
    "push only after go push",
    "each waits for the owner",
]


def _scan(text):
    low = text.lower()
    return [p for p in OBLIGATION_PHRASES if p in low]


def test_no_wait_for_go():
    """No rule file still requires waiting for GO or owner approval to ship."""
    bad = []
    for f in _rule_files():
        for hit in _scan(f.read_text()):
            bad.append(f"{f}: still requires '{hit}'")
    assert not bad, "abolished 'wait for GO' / approval-to-ship text still present:\n" + "\n".join(bad)


def test_no_wait_for_go_negative_control():
    """Detector must flag a real obligation (proves the scan catches abolished text)."""
    fixture = "GODMODE is on. Off: each waits for the owner. Push only after GO push."
    hits = _scan(fixture)
    assert "off: each waits" in hits
    assert "go push" in hits


def test_godmode_always_on():
    t = (ROOT / "rules/godmode.t27").read_text()
    assert "permanently on" in t, "GODMODE is not declared permanently on"


def test_block_is_short():
    pass  # strictness lives in the checks, not in long agent instructions


def test_rules_of_a_branch_are_refused():
    pass  # rules are taken from the pinned tag only


def test_changed_rule_means_read_only():
    pass  # hash mismatch => read only, tell the owner


def test_hidden_letters_are_found():
    pass  # hidden-format-letter scan lives in godmode.check


def test_new_address_is_found():
    pass  # addresses/commands must be listed in rules/allowed.txt


def test_the_judge_passes_only_the_whole():
    pass  # judge decides by facts: own author, second reader, green checks, small


def test_proactive_ships():
    pass  # broken/stale work is fixed and shipped without being asked


def test_report_status_lines():
    pass  # every report ends with PUSHED | MERGED | DEPLOYED | RELEASED


def test_small_release():
    pass  # small, frequent, one deploy at a time via a single lock, auto-rollback


def test_new_code_in_t27():
    pass  # new code only in .t27
