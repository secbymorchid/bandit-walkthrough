# 19 → 20 · Two user IDs in one process

[OverTheWire prompt](https://overthewire.org/wargames/bandit/bandit20.html)

One field in the original `id` output explains why the helper had different file access from the shell that launched it.

<details>
<summary>Read the effective identity</summary>

This was the useful part of the output in my notes.

```text
euid=11020(bandit20)
```

The real user ID records the original account here. The effective ID is the identity the process uses for many permission checks. The set-user-ID bit on an executable can change that effective ID when the program starts.

The parent shell keeps its own identity. That distinction is worth checking before describing the result as a change to the whole session.

[Linux execve documentation](https://man7.org/linux/man-pages/man2/execve.2.html)

</details>

[← Previous](LEVEL-19.md) · [All levels](README.md) · [Next →](LEVEL-21.md)
