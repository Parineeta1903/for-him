import sys


def main():
    sys.stdout.write("$ ")
    sys.stdout.flush()

    for line in sys.stdin:
        command = line.strip()

        if command == "exit":
            break

        if command.startswith("echo "):
            sys.stdout.write(command[5:] + "\n")
        else:
            sys.stdout.write(f"{command}: command not found\n")

        sys.stdout.write("$ ")
        sys.stdout.flush()


if __name__ == "__main__":
    main()
