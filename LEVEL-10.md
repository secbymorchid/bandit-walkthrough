# 9 → 10 · Read the printable parts

[OverTheWire prompt](https://overthewire.org/wargames/bandit/bandit10.html)

The useful text is mixed in with binary data. A single equals sign produces a lot of noise. The clue mentions several in a row.

<details>
<summary>Separate the two jobs in the pipeline</summary>

```bash
strings data.txt | grep -F '=='
```

`strings` pulls out runs of printable characters. `grep -F` then looks for the literal pair `==` anywhere in each run. Read the matches in context, since that pair can appear in unrelated text too.

A tiny example with a zero byte between two strings makes the separation visible.

```console
$ printf 'count=42\0=== blue\n' | strings | grep -F '=='
=== blue
```

</details>

[← Previous](LEVEL-09.md) · [All levels](README.md) · [Next →](LEVEL-11.md)
