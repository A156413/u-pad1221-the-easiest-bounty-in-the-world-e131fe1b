#!/usr/bin/env python3
"""The Easiest Bounty in the World — one word: petrichor.

Writes exactly one English word (plus a trailing newline) to the output
file. Pure standard library, no dependencies.
"""

import argparse
import os
import sys

WORD = "petrichor"
DEFAULT_OUTPUT = "/output/entry.txt"


def expected_bytes():
    """The exact bytes the output file must contain."""
    return (WORD + "\n").encode("utf-8")


def write_word(path):
    """Write the word to path, chmod 0644, then verify byte-for-byte."""
    data = expected_bytes()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    with open(path, "rb") as f:
        actual = f.read()
    if actual != data:
        raise SystemExit(
            "verification failed: %s contains %r, expected %r"
            % (path, actual, data)
        )
    return data


def check_file(path):
    """Check that path already contains exactly the word plus newline."""
    try:
        with open(path, "rb") as f:
            actual = f.read()
    except FileNotFoundError:
        raise SystemExit(
            "check failed: %s does not exist (run without --check first)"
            % path
        )
    except IsADirectoryError:
        raise SystemExit("check failed: %s is a directory, not a file" % path)
    except OSError as exc:
        raise SystemExit("check failed: cannot read %s: %s" % (path, exc))
    expected = expected_bytes()
    if actual != expected:
        raise SystemExit(
            "check failed: %s contains %r (%d bytes), expected %r (%d bytes)"
            % (path, actual, len(actual), expected, len(expected))
        )
    return True


def list_info(path):
    """Print metadata about the word and the output file."""
    data = expected_bytes()
    print("word: %s" % WORD)
    print("letters: %d" % len(WORD))
    print("output: %s" % path)
    print("bytes: %d (word plus one trailing newline)" % len(data))
    if os.path.exists(path):
        with open(path, "rb") as f:
            actual = f.read()
        print("on disk: %r (%s)" % (actual, "match" if actual == data else "MISMATCH"))
    else:
        print("on disk: (not written yet)")


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Write one word (%s) to the output file." % WORD
    )
    parser.add_argument(
        "--output",
        default=os.environ.get("OUTPUT_PATH", DEFAULT_OUTPUT),
        help="output file path (default: $OUTPUT_PATH or %(default)s)",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="only verify the output file, do not write it",
    )
    parser.add_argument(
        "--quiet",
        action="store_true",
        help="do not print the word",
    )
    parser.add_argument(
        "--list",
        action="store_true",
        help="print metadata about the word and the output file, then exit",
    )
    args = parser.parse_args(argv)

    if args.list:
        list_info(args.output)
        return 0
    if args.check:
        check_file(args.output)
    else:
        write_word(args.output)
    if not args.quiet:
        print(WORD)
    return 0


if __name__ == "__main__":
    sys.exit(main())
