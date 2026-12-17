# 17 → 18 · Read a diff in the right direction

[OverTheWire prompt](https://overthewire.org/wargames/bandit/bandit18.html)

Which file did you put first? Reverse the arguments and the same change tells the opposite story.

<details>
<summary>Read the changed pair</summary>

```bash
diff passwords.old passwords.new
```

In the default output, `<` belongs to the first file and `>` to the second. Here's a harmless comparison.

```console
$ printf 'blue\n' > old
$ printf 'green\n' > new
$ diff old new || test "$?" -eq 1
1c1
< blue
---
> green
```

`1c1` means line 1 in the first file changed to line 1 in the second. The check after `diff` accepts exit status 1 for a difference. A higher status still signals an error.

</details>

[← Previous](LEVEL-17.md) · [All levels](README.md) · [Next →](LEVEL-19.md)
