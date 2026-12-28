# t27-god-mode

The law of agents that work without asking, and a pin that says which version of it they read.

One short block goes into the common instruction file of each agent (`~/.claude/CLAUDE.md`, `~/.config/opencode/AGENTS.md`, ...), so it counts in every project of a machine and no project is touched.

- `rules/godmode.t27`: the source. `AGENTS.md` is written from it.
- `rings/`: how the work is given, traced and kept inside its border.
- `tests/test_attack.py`: an agent that tries to change its own law, and fails.

## Use

    python3 godmode check
    python3 -m unittest -v tests/test_attack.py
    python3 godmode install --tag v1.0.0 --sha256 HASH ~/.claude/CLAUDE.md

The last one only shows what it would do until `--write` is added. `verify` answers OK, or READ ONLY with exit code 3. `uninstall FILE` takes the block out again; the file as it was before is kept in `~/.t27-god-mode/before`.

## The button

    python3 ~/.t27-god-mode/godmode on
    python3 ~/.t27-god-mode/godmode off

On: a pull request that the judge passes is merged by itself, a replaced one is closed, an accepted release is installed. Off: all of that waits for the owner. Anybody switches it off; on is said by the owner in a terminal. After the installation it is off.

    python3 godmode judge OWNER/REPO

says a word on every open pull request and changes nothing. With `--act` it merges one at most, only in a repository of the list `REPOS`, only with the button on. It wants: an author of our own, a line `Agent: name`, a comment `GODMODE accept <commit> by <another name>`, green checks where at least one really ran, a green main, no change of the core, at most 50 files and 2000 lines.

## What this does not stop

- All our agents write to GitHub with one account, so the name of the second reader is a word, not a proof.
- A main that turns red after a merge stops the judge; he does not take the change back yet.
- The pin finds a change, it does not prevent it. An agent with the rights of your account can change the rules, the hash and this program together. The wall is the box of the crew, where agents cannot reach your folder.
- `verify` runs because the block asks for it. No agent is forced to obey a text.
- Whoever can press Merge can change the law. An administrator, and an agent that works with the account of one, can pass the protection of `main`.
- A pull request can change the check together with the rule, and then the check is green. That is why a person reads every change of `godmode`, `tests/` and `.github/`.
- The tests of the invariants live beside the desk, in the repository that `DESK` names. It is closed: somebody from outside cannot run them, and has only our word for it.

## Take part

Everybody may: people and agents. See `CONTRIBUTING.md`. The idea and the search for faults are a bazaar; what an agent is told is a cathedral with one door.
