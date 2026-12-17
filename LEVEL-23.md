# 22 → 23 · A filename that looks random

[OverTheWire prompt](https://overthewire.org/wargames/bandit/bandit23.html)

This job computes a name each time it runs. Which parts of the input actually change between runs?

<details>
<summary>Check the exact bytes</summary>

The script uses the account running the job as part of a string, then takes an MD5 digest of the string. With the same account and the same bytes, the result is repeatable.

A newline is easy to overlook. Compare the byte counts for a harmless sample.

```console
$ printf 'reports' | wc -c
7
$ printf 'reports\n' | wc -c
8
```

Those inputs produce different digests. That explains why two commands that look almost identical can produce different filenames. The privacy of the output still depends on who can read the file and its directory.

</details>

[← Previous](LEVEL-22.md) · [All levels](README.md) · [Next →](LEVEL-24.md)
