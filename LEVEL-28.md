# 27 → 28 · What did Git check out?

[OverTheWire prompt](https://overthewire.org/wargames/bandit/bandit28.html)

The first Git exercise is about the files you can see straight after cloning. There's no need to start with the history.

<details>
<summary>Inspect the working tree</summary>

Use the repository address from the level prompt. A fresh directory keeps the game checkout separate from your own projects.

```bash
git status --short --branch
git ls-files
cat README
```

Run these inside the game checkout. The spelling of `README` comes from the listing. This walkthrough uses `README.md` instead, so the same filename won't work in both places.

`git ls-files` lists tracked paths in the index. It answers a different question from `ls`, which also sees untracked files. Here is the difference in an empty practice directory.

```console
$ git init -q -b main
$ touch README scratch
$ git add README
$ git ls-files
README
```

</details>

[← Previous](LEVEL-27.md) · [All levels](README.md) · [Next →](LEVEL-29.md)
