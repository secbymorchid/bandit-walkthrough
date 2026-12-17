"""Check the level index and optionally replay the offline examples on Linux."""

import argparse
import bz2
import gzip
import io
import os
import re
import subprocess
import tarfile
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
PAGES = [f"LEVEL-{n:02d}.md" for n in range(34)]
BLOCK = re.compile(r"^```(bash|text|console)\n(.*?)^```$", re.MULTILINE | re.DOTALL)


def read_page(name):
    text = (ROOT / name).read_text(encoding="utf-8")
    prose = BLOCK.sub("", text)
    if "```" in prose:
        raise ValueError(f"{name}: check the code fences")
    if prose.count("<details>") != prose.count("</details>"):
        raise ValueError(f"{name}: unclosed details section")
    for link in re.findall(r"\]\(([^)]+)\)", prose):
        if not link.startswith("https://") and not (ROOT / link).is_file():
            raise ValueError(f"{name}: broken link to {link}")
    return text


def check_index():
    index = read_page("README.md")
    pages = {}
    for n, name in enumerate(PAGES):
        page = read_page(name)
        links = ["README.md", f"https://overthewire.org/wargames/bandit/bandit{n}.html"]
        if n > 0:
            links.append(PAGES[n - 1])
        if n + 1 < len(PAGES):
            links.append(PAGES[n + 1])
        for link in links:
            if f"]({link})" not in page:
                raise ValueError(f"{name}: missing link to {link}")
        title = page.splitlines()[0].removeprefix("# ")
        if f"[{title}]({name})" not in index:
            raise ValueError(f"README.md: missing or outdated entry for {name}")
        pages[name] = page
    return pages


def shell(command, directory, data=None):
    # Keep the practice repos away from the reader's Git config and hooks.
    env = {
        "HOME": directory,
        "TMPDIR": directory,
        "LC_ALL": "C",
        "PATH": os.environ["PATH"],
        "GIT_CONFIG_NOSYSTEM": "1",
    }
    return subprocess.run(
        ["bash", "-eo", "pipefail", "-c", command],
        cwd=directory,
        env=env,
        input=data,
        stdout=subprocess.PIPE,
        timeout=15,
        check=True,
    ).stdout


def replay(name, transcript):
    if not transcript.startswith("$ "):
        raise ValueError(f"{name}: a console example must start with a $ prompt")
    with TemporaryDirectory() as directory:
        for entry in re.split(r"^\$ ", transcript, flags=re.MULTILINE)[1:]:
            command, _, expected = entry.partition("\n")
            actual = shell(command, directory).decode()
            if actual != expected:
                raise ValueError(
                    f"{name}: {command}\nExpected {expected!r}, got {actual!r}"
                )
    print(f"{name} passed")


def tar_member(name, content):
    stream = io.BytesIO()
    with tarfile.open(fileobj=stream, mode="w") as archive:
        member = tarfile.TarInfo(name)
        member.size = len(content)
        archive.addfile(member, io.BytesIO(content))
    return stream.getvalue()


def check_archive(page):
    # Pack from the inside out so the walkthrough can unpack it in order.
    original = b"end of the sample\n"
    inner = tar_member("data8.bin", gzip.compress(original))
    middle = tar_member("data6.bin", bz2.compress(inner))
    outer = tar_member("data5.bin", middle)
    packed = gzip.compress(bz2.compress(gzip.compress(outer)))
    steps = [body for kind, body in BLOCK.findall(page) if kind == "bash"]
    with TemporaryDirectory() as directory:
        dump = shell("xxd", directory, packed)
        Path(directory, "data.txt").write_bytes(dump)
        output = shell("\n".join(steps), directory)
        if not output.endswith(original):
            raise ValueError("LEVEL-13.md: the final text differs from the original")
    print("LEVEL-13.md unpacked all eight layers")


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument(
        "--run-examples",
        action="store_true",
        help="execute shell examples from a trusted checkout",
    )
    args = cli.parse_args()
    pages = check_index()
    print(f"Checked the index, local links and navigation for {len(pages)} notes.")
    if args.run_examples:
        count = 0
        for name, page in pages.items():
            for kind, body in BLOCK.findall(page):
                if kind == "bash":
                    # Check syntax without starting an SSH session.
                    shell("bash -n", ROOT, body.encode())
                if kind == "console":
                    replay(name, body)
                    count += 1
        if not count:
            raise ValueError("No offline examples found")
        print(f"Verified {count} offline examples.")
        check_archive(pages["LEVEL-13.md"])


if __name__ == "__main__":
    main()
