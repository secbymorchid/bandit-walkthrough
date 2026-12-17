# 1 → 2 · Why cat waits at a dash

[OverTheWire prompt](https://overthewire.org/wargames/bandit/bandit2.html)

If `cat -` sits there with a blank line, the terminal is still working. What is `cat` waiting to read?

<details>
<summary>Compare a dash with a path</summary>

`cat` treats a lone `-` as standard input. On a terminal, Ctrl+D on an empty line ends that input. Putting quotes around the dash still passes the very same argument.

```bash
cat ./-
```

Now `cat` receives a path. Even `cat -- -` would still read standard input, because the dash has a meaning of its own after option parsing ends.

Try the two cases in an empty directory.

```console
$ printf 'from disk\n' > ./-
$ printf 'from the pipe\n' | cat -
from the pipe
$ cat ./-
from disk
```

</details>

[← Previous](LEVEL-01.md) · [All levels](README.md) · [Next →](LEVEL-03.md)
