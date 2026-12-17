# 29 → 30 · Read another branch in place

[OverTheWire prompt](https://overthewire.org/wargames/bandit/bandit30.html)

A fresh clone normally checks out one branch. What else did Git fetch?

<details>
<summary>Compare two snapshots without switching branches</summary>

```bash
git branch -a
```

The listing in my notes included a development branch. In a clone where it appears as `remotes/origin/dev`, you can compare its README with the current one directly.

```bash
git diff HEAD origin/dev -- README
git show origin/dev:README
```

The first command shows the change. The second prints the version on that branch. Neither changes your working tree.

I originally called this a privilege escalation. My own listing only showed that Git had already fetched the branch. The lesson is about what a reader of the repository can see, even when the default branch looks clean.

</details>

[← Previous](LEVEL-29.md) · [All levels](README.md) · [Next →](LEVEL-31.md)
