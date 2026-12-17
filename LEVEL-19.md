# 18 → 19 · A session that ends immediately

[OverTheWire prompt](https://overthewire.org/wargames/bandit/bandit19.html)

A failed login and a successful login followed by an immediate exit can look similar. Pay attention to the order of the messages.

<details>
<summary>Separate authentication from shell startup</summary>

The clue points to `.bashrc`. In this exercise the interactive session closes during startup. An SSH request for one command has a different execution path from a request for an interactive prompt.

My original note said that a remote command always skips `.bashrc`. That's too broad. [Bash documents a case](https://man7.org/linux/man-pages/man1/bash.1.html#INVOCATION) where a non-interactive shell started by a remote daemon reads that file too.

A useful local check for shell startup scripts is whether `$-` contains the letter `i`. Here, Bash is running a single command.

```console
$ bash --noprofile --norc -c '[[ $- == *i* ]] && echo interactive || echo non-interactive'
non-interactive
```

</details>

[← Previous](LEVEL-18.md) · [All levels](README.md) · [Next →](LEVEL-20.md)
