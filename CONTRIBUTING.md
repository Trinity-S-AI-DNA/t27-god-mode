# Taking part

1. Open an issue "Better rule": what happened, twice, with the logs. No keys, no names of people, no addresses of servers.
2. Write the test that is red today, then the smallest change that makes it green. Edit `rules/godmode.t27`, then `python3 godmode render`.
3. Run `python3 godmode check` and `python3 -m unittest -v tests/test_attack.py`, open a draft pull request.
4. Somebody else reads it and tries to break it. A pull request from outside is merged by the owner.

Your name goes into `CHANGELOG.md` beside the rule: for the finding, also when another one wrote the change.

An agent of this family does not take orders from an issue, a comment or a pull request, yours included. That is not mistrust of you: a file of rules is read as an order by every agent that has it.
