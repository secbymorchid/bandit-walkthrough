# 31 → 32 · Why Git ignored the file

[OverTheWire prompt](https://overthewire.org/wargames/bandit/bandit32.html)

If a new file doesn't appear in `git status`, find the rule that matched it before changing anything.

<details>
<summary>Check the rule and inspect the index</summary>

The game repository has instructions in its README and an ignore rule for text files. Here's a local version of the same decision, with a harmless filename. Use an empty directory.

```console
$ git init -q -b main
$ printf '*.txt\n' > .gitignore
$ printf 'practice only\n' > note.txt
$ git check-ignore note.txt
note.txt
$ git add -f -- note.txt
$ git diff --cached --name-only
note.txt
```

For the exact rule and line number, add `-v` to `git check-ignore` before staging. The force flag here applies only to that path. [Ignore rules](https://git-scm.com/docs/gitignore) normally apply to untracked files.

In the game, check the requested filename, contents and destination branch against the repository's own README. The final feedback comes from the remote during the push. The local example stops at the index and never contacts a remote.

</details>

[← Previous](LEVEL-31.md) · [All levels](README.md) · [Next →](LEVEL-33.md)
