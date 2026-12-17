# 25 → 26 · When the login program is a pager

[OverTheWire prompt](https://overthewire.org/wargames/bandit/bandit26.html)

A successful login can show a page of text and then close. Which program was actually started for the account?

<details>
<summary>Follow the display program</summary>

The account entry in my notes names `/usr/bin/showtext` as the login program. The script hands the text to `more` and exits when the pager finishes.

Why would the same account behave differently in two terminals? A pager can finish immediately if everything fits on screen. With more text than available rows it may wait for input.

That matters when reviewing a restricted account. The behaviour of every interactive program it starts belongs in the review, including what each program lets a user do while it waits.

</details>

[← Previous](LEVEL-25.md) · [All levels](README.md) · [Next →](LEVEL-27.md)
