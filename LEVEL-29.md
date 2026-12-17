# 28 → 29 · What an older commit remembers

[OverTheWire prompt](https://overthewire.org/wargames/bandit/bandit29.html)

A file looks clean today. Can you tell what changed without checking out an old version?

<details>
<summary>Read the history of one file</summary>

```bash
git log --oneline -- README
git log -p -- README
```

The first command gives you the commit subjects. The second shows the patches. Read the removed lines as carefully as the additions.

You can see the same effect in this walkthrough's own history. From a full clone of **this repository**, try the following read-only example.

```bash
git show 8eb6b36:README.md | head -n 1
```

```text
# OverTheWire Bandit – Solution Walkthrough
```

That's the title of the original README from December 2025. The file in your working directory stays exactly where it was.

If a real credential appears in a commit, [revoke or rotate it first](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository). Editing the current file leaves the earlier snapshot available.

</details>

[← Previous](LEVEL-28.md) · [All levels](README.md) · [Next →](LEVEL-30.md)
