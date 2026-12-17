# 24 → 25 · Count failed attempts

[OverTheWire prompt](https://overthewire.org/wargames/bandit/bandit25.html)

Suppose a service logs a single connection. How many failed checks might have happened inside it?

<details>
<summary>Compare connection counts with application events</summary>

The exercise combines a password with four decimal digits. Four positions with ten choices each give 10,000 possible codes. The useful question for monitoring is how many attempts an account can make before the service intervenes.

Here's a small, invented log. All the events share one connection ID.

```console
$ printf 'c7 failed\nc7 failed\nc7 success\n' | grep -c ' failed$'
2
```

A connection counter would show one. The application recorded two failures and a success. Neither number by itself tells you whether the activity was malicious.

I used the same distinction in my [SSH log analysis project](https://github.com/secbymorchid/Automated-SSH-Brute-Force-Detection-Intelligence-Pipeline). It counts failed password records by source and destination over a five-minute window. This example uses a different log format.

[OWASP on login throttling](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html#login-throttling)

</details>

[← Previous](LEVEL-24.md) · [All levels](README.md) · [Next →](LEVEL-26.md)
