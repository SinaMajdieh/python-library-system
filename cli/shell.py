import shlex
import sys
import argparse


def start_shell(parser: argparse.ArgumentParser):
    print("Library Interactive Shell")
    print("Type 'help' or '--help' for commands, 'exit' to quit.\n")

    while True:
        try:
            raw = input("library> ").strip()

            if not raw:
                continue

            if raw in ("exit", "quit"):
                print("Bye!")
                sys.exit(0)

            if raw == "help":
                parser.print_help()
                continue

            argv = shlex.split(raw)

            try:
                args = parser.parse_args(argv)
                args.func(args)
            except SystemExit:
                # argparse error → stay in shell
                continue

        except KeyboardInterrupt:
            print("\nBye!")
            sys.exit(0)
