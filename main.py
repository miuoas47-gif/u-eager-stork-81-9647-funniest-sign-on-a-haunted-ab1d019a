#!/usr/bin/env python3
"""Print the funniest sign to hang on a haunted server room door.

The sign is a warning to anyone entering: the haunting is real, but the
scariest part is the eternal on-call rotation.
"""

SIGN = (
    "WARNING: This server room is haunted -- the ghosts don't crash the "
    "servers; they just page the on-call engineer at 3 a.m. forever, "
    "and nobody can close the ticket."
)


def main():
    print(SIGN)


if __name__ == "__main__":
    main()
