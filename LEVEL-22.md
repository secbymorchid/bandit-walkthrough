# 21 → 22 · Follow a scheduled job

[OverTheWire prompt](https://overthewire.org/wargames/bandit/bandit22.html)

The schedule tells you when a job runs. The most interesting part of this one is what happens to the output.

<details>
<summary>Read the job from left to right</summary>

In the system job file, I followed the account field to the script and then looked at the destination of its output. Here is a made-up example with the same layout.

```text
* * * * * reports /usr/local/bin/daily-count
```

The five stars mean every minute, despite the script's name. `reports` is the account for this job. A personal crontab omits that extra field.

The Bandit job copies data to a temporary file. My old note recorded the temporary name, which skipped the important question. Who can read the copy once the job has finished?

That is a separate permissions check from the one on the original file.

</details>

[← Previous](LEVEL-21.md) · [All levels](README.md) · [Next →](LEVEL-23.md)
