# 5 → 6 · Find a file by size and mode

[OverTheWire prompt](https://overthewire.org/wargames/bandit/bandit6.html)

The clue gives a byte count. Check which unit `find` uses when you supply a number with no suffix.

<details>
<summary>Combine the filters and check the contents</summary>

```bash
find inhere -type f -size 1033c ! -executable -exec file {} \;
```

The `c` means bytes. Without it, GNU `find` counts 512-byte blocks, rounding up. The execution test uses the permissions of the account running the search.

The last part passes each match to `file`. That matters because a non-executable file could still be binary. My match was `inhere/maybehere07/.file2`.

```bash
cat inhere/maybehere07/.file2
```

To see the units for yourself, try this in a scratch directory.

```console
$ printf 'abc\n' > sample
$ find sample -type f -size 4c
sample
$ find sample -type f -size 1
sample
```

</details>

[← Previous](LEVEL-05.md) · [All levels](README.md) · [Next →](LEVEL-07.md)
