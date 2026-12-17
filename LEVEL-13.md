# 12 → 13 · Rebuild a file from a hexdump

[OverTheWire prompt](https://overthewire.org/wargames/bandit/bandit13.html)

One missing flag in my original notes changed the entire exercise. Before touching any of the archives, check whether you're looking at bytes or a text representation of them.

<details>
<summary>Reverse the dump and identify each layer</summary>

I wrote `xxd data.txt > data.bin` in the original walkthrough. That makes a second dump. The `-r` flag reverses the first one. You can check the difference without logging in.

```console
$ printf 'Bandit\n' | xxd > sample.hex
$ xxd -r sample.hex
Bandit
```

On the game host, start beside `data.txt`. Keep the original intact and work in a fresh directory.

```bash
work=$(mktemp -d) || exit 1
xxd -r data.txt > "$work/layer0"
cd "$work" || exit 1
file layer0
```

My notes recorded the following sequence. The filenames inside each tar archive come from its listing. If yours differ, use the name you see there.

```bash
gzip -dc layer0 > layer1
file layer1
bzip2 -dc layer1 > layer2
file layer2
gzip -dc layer2 > layer3
file layer3
```

The next two layers were tar archives. Listing each one first tells you which member to read. The capital `O` in `-xOf` sends that member to standard output.

```bash
tar -tf layer3
tar -xOf layer3 data5.bin > layer4
file layer4
tar -tf layer4
tar -xOf layer4 data6.bin > layer5
file layer5
```

The last three steps were bzip2, tar and gzip.

```bash
bzip2 -dc layer5 > layer6
file layer6
tar -tf layer6
tar -xOf layer6 data8.bin > layer7
file layer7
gzip -dc layer7 > result
file result
cat result
```

Stop if a type differs from the one you expected. The intermediate files are there so you can go back one step. When you're done, leave the directory and clean up the files you created.

</details>

[← Previous](LEVEL-12.md) · [All levels](README.md) · [Next →](LEVEL-14.md)
