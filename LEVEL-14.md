# 13 → 14 · Which machine has the key?

[OverTheWire prompt](https://overthewire.org/wargames/bandit/bandit14.html)

Start by naming the machine where your SSH client is running. That determines where it looks for an identity file and what `localhost` means.

<details>
<summary>Separate the client, the account and the port</summary>

My old example switched to `localhost` and silently used the default SSH port. That made it hard to tell which endpoint the command was supposed to reach.

| Piece | What it selects |
| --- | --- |
| `-i` | The identity file on the client |
| `-p` | The port on the SSH server |
| User before `@` | The account requested on that server |

The level supplies `sshkey.private`. Keep the private key out of copied terminal output and Git. The server checks a signature against the account's public key. It doesn't need a copy of the private key.

After login, `whoami` is a quick way to check which account the new session is using.

</details>

[← Previous](LEVEL-13.md) · [All levels](README.md) · [Next →](LEVEL-15.md)
