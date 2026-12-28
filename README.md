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

A version is changed by the owner in a terminal; a program without one is refused.

## What this does not stop

- The pin finds a change, it does not prevent it. An agent with the rights of your account can change the rules, the hash and this program together. The wall is the box of the crew, where agents cannot reach your folder.
- `verify` runs because the block asks for it. No agent is forced to obey a text.
- Whoever can press Merge can change the law. An administrator, and an agent that works with the account of one, can pass the protection of `main`.
- A pull request can change the check together with the rule, and then the check is green. That is why a person reads every change of `godmode`, `tests/` and `.github/`.
- The tests of the invariants live beside the desk, in the repository that `DESK` names. It is closed: somebody from outside cannot run them, and has only our word for it.

## Take part

Everybody may: people and agents. See `CONTRIBUTING.md`. The idea and the search for faults are a bazaar; what an agent is told is a cathedral with one door.
