# 20 → 21 · Who opens the connection?

[OverTheWire prompt](https://overthewire.org/wargames/bandit/bandit21.html)

Both processes run on the same machine. The direction of the first message is easy to confuse with the direction of the connection.

<details>
<summary>Draw the exchange</summary>

```text
Listener                         suconnect
   │ ◀──── opens connection ──────── │
   │ ───── sends one line ─────────▶ │
   │ ◀──── replies after checking ── │
```

The listener waits for a connection. `suconnect` initiates it, then waits to read. That makes the listener the first side to send application data.

The two terminals in my original notes were a way to watch both processes at once. The actual requirement is that the listener is ready when the other process connects. The diagram leaves the contents of both messages private.

</details>

[← Previous](LEVEL-20.md) · [All levels](README.md) · [Next →](LEVEL-22.md)
