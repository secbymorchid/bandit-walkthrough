# 16 → 17 · A reply can be an echo

[OverTheWire prompt](https://overthewire.org/wargames/bandit/bandit17.html)

If a service sends back exactly what it received, what have you actually learned?

<details>
<summary>Keep three observations separate</summary>

My first write-up recorded one port number. That number was the least useful part of the exercise. Three observations explain the decision much better.

| Observation | What remains open |
| --- | --- |
| A connection opens. | Which protocol does the service expect? |
| A TLS handshake completes. | Which application is behind it? |
| The reply repeats the input. | Did the application do anything beyond echoing the line? |

The Bandit prompt distinguishes the echo services from the one with a different response. A useful lab note can record the type of response without including its contents. The result here includes private key material, which stays out of the repository.

</details>

[← Previous](LEVEL-16.md) · [All levels](README.md) · [Next →](LEVEL-18.md)
