# 7 → 8 · Search for a whole word

[OverTheWire prompt](https://overthewire.org/wargames/bandit/bandit8.html)

A short search can also match a longer word. Decide how much of the line actually identifies the record you want.

<details>
<summary>Compare two matches</summary>

```bash
grep -w 'millionth' data.txt
```

`grep` prints the entire matching line, so you can read the field next to the word. The `-w` matters when other words share the same ending.

```console
$ printf 'tenmillionth red\nmillionth blue\n' | grep -w 'millionth'
millionth blue
```

</details>

[← Previous](LEVEL-07.md) · [All levels](README.md) · [Next →](LEVEL-09.md)
