# 32 → 33 · The uppercase prompt

[OverTheWire prompt](https://overthewire.org/wargames/bandit/bandit33.html)

The last prompt changes the text you enter. Does that tell you what the program will actually execute?

<details>
<summary>Follow the input through two stages</summary>

In my notes, typing `ls` produced an error about `LS`. The spelling in the error is the useful evidence. Something transformed the line before command lookup.

Here's a local model of just that transformation. It prints text and never executes it.

```console
$ printf 'report-07.txt\n' | LC_ALL=C tr 'a-z' 'A-Z'
REPORT-07.TXT
```

The letters changed. The digits and punctuation survived. A shell gives some punctuation a meaning of its own when it parses input, so changing the case of letters is a poor way to restrict what a user can do.

For a tool that only needs to display a report, I would let the user choose from known report names and open the selected file directly.

That brings these notes back to [the file called `-`](LEVEL-02.md). In both exercises the important question is which program interprets the characters next.

</details>

[← Previous](LEVEL-32.md) · [All levels](README.md)
