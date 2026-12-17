# 26 → 27 · Which account did the helper use?

[OverTheWire prompt](https://overthewire.org/wargames/bandit/bandit27.html)

This level brings back a detail from [19 → 20](LEVEL-20.md). The helper has an owner, the shell has a user, and the running process has an effective identity.

<details>
<summary>Compare the evidence from both levels</summary>

In the first set-user-ID exercise I had the output of `id`. Here I recorded a single name from `whoami`. They answer slightly different questions.

| Observation | What it describes |
| --- | --- |
| Owner and mode shown by `ls -l` | The executable on disk |
| `whoami` | The effective account of the process running it |
| `id` | User and group IDs, including the effective ID when it differs |

In the original example the helper reported `bandit27`. That observation applies to the helper's process. The shell that started it is still a separate process.

</details>

[← Previous](LEVEL-26.md) · [All levels](README.md) · [Next →](LEVEL-28.md)
