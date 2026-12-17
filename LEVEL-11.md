# 10 → 11 · Decode Base64

[OverTheWire prompt](https://overthewire.org/wargames/bandit/bandit11.html)

You already know the encoding. Check the direction of the command before running it on the file.

<details>
<summary>Decode a known example first</summary>

```console
$ printf 'Bandit\n' | base64
QmFuZGl0Cg==
$ printf 'QmFuZGl0Cg==\n' | base64 -d
Bandit
```

The newline after `Bandit` is part of the encoded input. Leave it out and the encoded text changes.

```bash
base64 -d data.txt
```

Nothing in this round trip required a key. If a log contains Base64-encoded private data, treat the log as private too.

</details>

[← Previous](LEVEL-10.md) · [All levels](README.md) · [Next →](LEVEL-12.md)
