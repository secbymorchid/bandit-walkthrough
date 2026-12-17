# 0 → 1 · Start in the home directory

[OverTheWire prompt](https://overthewire.org/wargames/bandit/bandit1.html)

Before guessing a path, check where the shell put you. Linux filenames are case-sensitive, so the spelling in the directory listing matters.

<details>
<summary>Find the first file</summary>

```bash
pwd
ls
cat ./readme
```

`ls` gives the name `readme` in lower case. The `./` means “in this directory”. It's optional here, but that same prefix solves a much less obvious problem in the next level.

If you have already moved somewhere else, `cd ~` takes you back to your home directory.

</details>

[← Previous](LEVEL-00.md) · [All levels](README.md) · [Next →](LEVEL-02.md)
