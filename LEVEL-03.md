# 2 → 3 · Spaces and leading dashes

[OverTheWire prompt](https://overthewire.org/wargames/bandit/bandit3.html)

There are two separate questions here. How many arguments will the shell pass, and what will the program do with the first one?

<details>
<summary>Keep the whole filename together</summary>

```bash
ls -A
cat "./--spaces in this filename--"
```

The quotes keep the spaces in one argument. The `./` puts a dot at the start of that argument, so `cat` reads it as a path. The dashes at the end are part of the name too.

Here is the same idea with a shorter filename. Both commands read the same file.

```console
$ printf 'draft\n' > './--my notes--'
$ cat './--my notes--'
draft
$ cat -- '--my notes--'
draft
```

In the last line, the separate `--` ends option processing.

</details>

[← Previous](LEVEL-02.md) · [All levels](README.md) · [Next →](LEVEL-04.md)
