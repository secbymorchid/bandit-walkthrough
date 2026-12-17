# 14 → 15 · Where is localhost?

[OverTheWire prompt](https://overthewire.org/wargames/bandit/bandit15.html)

The word `localhost` appears in both local and remote terminals. It points to a different place in each.

<details>
<summary>Trace the connection from the prompt</summary>

The SSH session is already open. A second program starts inside that session, so its loopback connection stays on the game host.

```text
Your terminal ── SSH ──▶ Bandit shell ── local TCP ──▶ level service
```

In the exercise, `nc` is the text client. The service expects a complete line. An open connection with no response can simply mean the other end is waiting for a newline.

Label the two ports separately in your notes. One gets you into the shell. The other belongs to the service inside the exercise.

</details>

[← Previous](LEVEL-14.md) · [All levels](README.md) · [Next →](LEVEL-16.md)
