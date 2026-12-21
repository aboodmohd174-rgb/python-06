#!/usr/bin/env python3
import sys


def main() -> None:
    if len(sys.argv) != 3:
        print("none")
        return

    keyword = sys.argv[1]
    text = sys.argv[2]

    if not keyword:
        print("none")
        return

    count = text.count(keyword)
    if count == 0:
        print("none")
    else:
        print(count)


if __name__ == "__main__":
    main()
