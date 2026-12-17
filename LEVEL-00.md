# Level 0 · The first SSH login

[OverTheWire prompt](https://overthewire.org/wargames/bandit/bandit0.html)

Start in a terminal on your own computer. The [game page](https://overthewire.org/wargames/bandit/) explains the numbering. This is the only note about getting connected. The next one starts inside the session.

<details>
<summary>Connect and check which account you’re using</summary>

Use the login details from the prompt above. The lowercase `-p` selects the port.

```bash
ssh -p 2220 bandit0@bandit.labs.overthewire.org
```

The password prompt stays blank while you type. Once you have a shell, check where you landed.

```bash
whoami
pwd
```

The first command should print `bandit0`. The second gives you a reference point for the first few file searches.

When you change levels, use the new account name in a fresh connection from your own terminal. Keep the passwords out of your notes here.

</details>

[All levels](README.md) · [Next →](LEVEL-01.md)
