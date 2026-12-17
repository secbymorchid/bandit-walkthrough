# 30 → 31 · What does the tag point to?

[OverTheWire prompt](https://overthewire.org/wargames/bandit/bandit31.html)

A tag has a name and a target. The target doesn't have to be a commit.

<details>
<summary>Ask Git for the object type</summary>

```bash
git tag --list
git for-each-ref --format='%(refname:short) %(objecttype)' refs/tags
```

If the type is `tag`, you're looking at an annotated tag object. If it's `blob`, the reference points directly at file content. Use `git show` with the name from your own listing to see what Git stored.

You can reproduce the second case without creating a commit. Start in a new, empty directory.

```console
$ git init -q -b main
$ printf 'first draft\n' | git hash-object -w --stdin > object-id
$ git tag draft "$(cat object-id)"
$ git cat-file -t draft
blob
$ git show draft
first draft
```

There's no file named `draft` in the working tree. The name lives under Git's tag references.

</details>

[← Previous](LEVEL-30.md) · [All levels](README.md) · [Next →](LEVEL-32.md)
