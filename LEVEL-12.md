# 11 → 12 · Undo ROT13

[OverTheWire prompt](https://overthewire.org/wargames/bandit/bandit12.html)

Moving thirteen places twice takes a letter back to its starting point. Try it on a mix of letters, digits and punctuation.

<details>
<summary>Follow one letter through the translation</summary>

```bash
LC_ALL=C tr 'A-Za-z' 'N-ZA-Mn-za-m' < data.txt
```

The two strings describe matching positions. Uppercase `A` maps to `N`, `N` maps back to `A` and lowercase letters follow the same rule. The C locale keeps the ranges predictable.

```console
$ printf 'Room 12!\n' | LC_ALL=C tr 'A-Za-z' 'N-ZA-Mn-za-m'
Ebbz 12!
$ printf 'Ebbz 12!\n' | LC_ALL=C tr 'A-Za-z' 'N-ZA-Mn-za-m'
Room 12!
```

</details>

[← Previous](LEVEL-11.md) · [All levels](README.md) · [Next →](LEVEL-13.md)
