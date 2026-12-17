# OverTheWire Bandit walkthrough

[![Check the notes](https://github.com/secbymorchid/bandit-walkthrough/actions/workflows/notes.yml/badge.svg?branch=main)](https://github.com/secbymorchid/bandit-walkthrough/actions/workflows/notes.yml)

My first write-up for [12 → 13](LEVEL-13.md) said to run `xxd` on a hexdump. That would give you a hexdump of a hexdump. The missing flag was `-r`.

These are my notes on [OverTheWire’s Bandit](https://overthewire.org/wargames/bandit/), from the first SSH login through level 33. Each page starts with a hint. Open the explanation when you want to compare approaches. For the later security exercises I’ve focused on how to interpret the evidence and what I’d check in a real system.

**[Start at level 0](LEVEL-00.md)** · [Try a shell example](LEVEL-09.md) · [See this README’s first version](LEVEL-29.md)

## Three examples you can try offline

| Question | Where to look |
| --- | --- |
| Why does `cat -` wait even when a file named `-` exists? | [Standard input and paths](LEVEL-02.md) |
| Why can `uniq -u` print the same line twice? | [Adjacent duplicates](LEVEL-09.md) |
| Can a Git tag point to a piece of text with no commit? | [Tags and blobs](LEVEL-31.md) |

In the examples, `$` marks a command and the lines underneath show its output. Use a fresh, empty directory for each example. The sample data stays local.

## Find a level

The filename is the level you’re trying to reach. For example, [LEVEL-09.md](LEVEL-09.md) covers 8 → 9.

<details>
<summary>0–7 · SSH, paths and file permissions</summary>

- [Level 0 · The first SSH login](LEVEL-00.md)
- [0 → 1 · Start in the home directory](LEVEL-01.md)
- [1 → 2 · Why cat waits at a dash](LEVEL-02.md)
- [2 → 3 · Spaces and leading dashes](LEVEL-03.md)
- [3 → 4 · The file that ls leaves out](LEVEL-04.md)
- [4 → 5 · Which file is text?](LEVEL-05.md)
- [5 → 6 · Find a file by size and mode](LEVEL-06.md)
- [6 → 7 · Owner, group and size](LEVEL-07.md)

</details>

<details>
<summary>7–13 · Text filters, encoding and archives</summary>

- [7 → 8 · Search for a whole word](LEVEL-08.md)
- [8 → 9 · Why sort comes before uniq](LEVEL-09.md)
- [9 → 10 · Read the printable parts](LEVEL-10.md)
- [10 → 11 · Decode Base64](LEVEL-11.md)
- [11 → 12 · Undo ROT13](LEVEL-12.md)
- [12 → 13 · Rebuild a file from a hexdump](LEVEL-13.md)

</details>

<details>
<summary>13–21 · Keys, connections and process identity</summary>

- [13 → 14 · Which machine has the key?](LEVEL-14.md)
- [14 → 15 · Where is localhost?](LEVEL-15.md)
- [15 → 16 · What a TLS handshake proves](LEVEL-16.md)
- [16 → 17 · A reply can be an echo](LEVEL-17.md)
- [17 → 18 · Read a diff in the right direction](LEVEL-18.md)
- [18 → 19 · A session that ends immediately](LEVEL-19.md)
- [19 → 20 · Two user IDs in one process](LEVEL-20.md)
- [20 → 21 · Who opens the connection?](LEVEL-21.md)

</details>

<details>
<summary>21–27 · Cron jobs, authentication and login programs</summary>

- [21 → 22 · Follow a scheduled job](LEVEL-22.md)
- [22 → 23 · A filename that looks random](LEVEL-23.md)
- [23 → 24 · Who can change a scheduled task?](LEVEL-24.md)
- [24 → 25 · Count failed attempts](LEVEL-25.md)
- [25 → 26 · When the login program is a pager](LEVEL-26.md)
- [26 → 27 · Which account did the helper use?](LEVEL-27.md)

</details>

<details>
<summary>27–33 · Git history, tags and the uppercase prompt</summary>

- [27 → 28 · What did Git check out?](LEVEL-28.md)
- [28 → 29 · What an older commit remembers](LEVEL-29.md)
- [29 → 30 · Read another branch in place](LEVEL-30.md)
- [30 → 31 · What does the tag point to?](LEVEL-31.md)
- [31 → 32 · Why Git ignored the file](LEVEL-32.md)
- [32 → 33 · The uppercase prompt](LEVEL-33.md)

</details>

## Checking the examples

[GitHub Actions](https://github.com/secbymorchid/bandit-walkthrough/actions/workflows/notes.yml) checks the navigation and compares the offline examples with their expected output on Ubuntu. It also rebuilds the nested archive in [12 → 13](LEVEL-13.md) from sample data. These checks never log in to Bandit.

To read a local copy, clone the repository. With Python 3.10 or later, the last command checks the Markdown and local links without running any shell examples.

```bash
git clone https://github.com/secbymorchid/bandit-walkthrough.git
cd bandit-walkthrough
python3 tests/check_notes.py
```

On a trusted Linux checkout, add `--run-examples` to run the shell examples too. That needs Bash, GNU core utilities, Git, `strings`, `xxd`, `file`, gzip, bzip2 and tar.

The game and prompts belong to the [OverTheWire community](https://overthewire.org/). Please follow the [game rules](https://overthewire.org/rules/) and keep passwords and private keys out of public write-ups.
