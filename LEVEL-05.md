# 4 → 5 · Which file is text?

[OverTheWire prompt](https://overthewire.org/wargames/bandit/bandit5.html)

Nearly identical names tell you very little about the contents. Ask `file` to inspect the candidates before sending any of them to your terminal.

<details>
<summary>Pick the text file from the listing</summary>

```bash
file inhere/*
```

In my listing, `inhere/-file07` was the only entry identified as ASCII text. A shortened version looked like this.

```text
inhere/-file06: data
inhere/-file07: ASCII text
inhere/-file08: data
```

```bash
cat inhere/-file07
```

The directory prefix already takes care of the leading dash. If your listing differs, follow the type reported by `file`.

</details>

[← Previous](LEVEL-04.md) · [All levels](README.md) · [Next →](LEVEL-06.md)
