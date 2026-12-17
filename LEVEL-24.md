# 23 → 24 · Who can change a scheduled task?

[OverTheWire prompt](https://overthewire.org/wargames/bandit/bandit24.html)

The previous jobs wrote files. This one also takes instructions from a directory. That changes which permissions matter.

<details>
<summary>Trace the ownership of each step</summary>

My original instructions gave everyone write access to a script and its output. That made it impossible to tell who could have changed either file. Here is the review I would do instead.

| Object | Question |
| --- | --- |
| Scheduled job | Which account runs it? |
| Input directory | Who can add or replace entries? |
| Selected file | Does the job check the owner and type before it acts? |
| Result | Can a different account modify the output? |

The issue in this exercise is the handoff between the account supplying a file and the account doing the work. Deleting the file afterwards doesn't tell us whether it was safe to run.

For a service I maintain, I would keep executable code in a directory controlled by the maintainer and treat submitted files as data.

</details>

[← Previous](LEVEL-23.md) · [All levels](README.md) · [Next →](LEVEL-25.md)
