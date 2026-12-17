# 3 → 4 · The file that ls leaves out

[OverTheWire prompt](https://overthewire.org/wargames/bandit/bandit4.html)

An empty listing can be misleading. Compare `ls` with `ls -A` in the same directory.

<details>
<summary>Look at the first character</summary>

```bash
ls -A inhere
cat inhere/...Hiding-From-You
```

The name in my listing began with three dots. One leading dot is enough for a normal `ls` to omit the entry. Only the exact names `.` and `..` refer to the current and parent directories.

A quick check in an empty directory shows why `-A` is handy.

```console
$ touch .one ...three visible
$ ls -1
visible
$ LC_ALL=C ls -1A
...three
.one
visible
```

</details>

[← Previous](LEVEL-03.md) · [All levels](README.md) · [Next →](LEVEL-05.md)
