# 6 → 7 · Owner, group and size

[OverTheWire prompt](https://overthewire.org/wargames/bandit/bandit7.html)

The search moves outside the home directory. Keep the file owner and group in separate columns when you read the clue.

<details>
<summary>Read the matches and the errors separately</summary>

```bash
find / -type f -user bandit7 -group bandit6 -size 33c
```

On the game host, some directories are outside the account's permissions. `find` writes matching paths to standard output and diagnostics to standard error. A permission warning for one directory doesn't invalidate a match elsewhere.

My original command ended in `2>/dev/null`. That hid every diagnostic, including a mistyped account name. If a search gives no matches, the first thing I'd do is leave the errors visible.

Check the owner, group and size of the matching path with `ls -l` before reading it.

</details>

[← Previous](LEVEL-06.md) · [All levels](README.md) · [Next →](LEVEL-08.md)
