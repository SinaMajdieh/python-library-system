import sys
from cli import shell
from cli.app import create_parser
from models.member import Member


def main(): 
    parser = create_parser()
    # args = parser.parse_args()
    # args.func(args)
    shell.start_shell(parser)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("Exiting...")
        sys.exit(0)
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)
