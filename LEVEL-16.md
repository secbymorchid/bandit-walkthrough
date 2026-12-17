# 15 → 16 · What a TLS handshake proves

[OverTheWire prompt](https://overthewire.org/wargames/bandit/bandit16.html)

The previous service accepted a line of text directly. Here the client and server have to agree on TLS before exchanging that line.

<details>
<summary>Read the connection output in two passes</summary>

First, look for a negotiated TLS version and cipher. Then read the certificate verification result separately. A session can be encrypted even when the client hasn't established who is on the other end.

My earlier description of `openssl s_client` made verification sound automatic. The diagnostic client can continue after a certificate error.

| Example output | What it tells you |
| --- | --- |
| `TLSv1.3` | The peers negotiated a protocol version. |
| `Verify return code: 18 (self-signed certificate)` | The client did not establish a trusted certificate chain in this example. |

Those lines are illustrative. For a real application, require both a trusted chain and a match for the expected service name.

[OpenSSL’s notes on verification errors](https://docs.openssl.org/3.4/man1/openssl-s_client/#options)

</details>

[← Previous](LEVEL-15.md) · [All levels](README.md) · [Next →](LEVEL-17.md)
