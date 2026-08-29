import sys


def main():
    sys.stdout.write("$ ")
    sys.stdout.flush()

    for line in sys.stdin:
        command = line.strip()

        if command == "exit":
            break

        sys.stdout.write(f"{command}: command not found\n")
        sys.stdout.write("$ ")
        sys.stdout.flush()


if __name__ == "__main__":
    main()
