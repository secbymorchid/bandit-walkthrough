# 8 → 9 · Why sort comes before uniq

[OverTheWire prompt](https://overthewire.org/wargames/bandit/bandit9.html)

Try predicting what `uniq -u` will print for three lines in the order blue, red, blue.

<details>
<summary>Run both versions</summary>

```console
$ printf 'blue\nred\nblue\n' > colours
$ uniq -u colours
blue
red
blue
$ sort colours | uniq -u
red
```

`uniq` compares neighbours. In the first run each group has length one, even though blue appears twice. Sorting puts the two blues together. The `-u` flag then keeps just the groups with one member.

For the level file, the same pipeline is enough.

```bash
sort data.txt | uniq -u
```

If you're curious about the discarded lines, replace `-u` with `-c` to see each group's count.

</details>

[← Previous](LEVEL-08.md) · [All levels](README.md) · [Next →](LEVEL-10.md)
