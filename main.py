# Entry program for a make.fun one-line contest.
LINE = "Sorry I knocked your coffee onto the keyboard — next time I'll aim for the part of the desk you weren't using, which, to be fair, is also where your productivity lives: nowhere."


def main():
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
