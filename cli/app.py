import argparse

from cli.handlers import book, member, loan, system, search
from cli.shell import start_shell


def create_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Library Management System CLI"
    )

    root = parser.add_subparsers(dest="domain", required=True)

    # ================= SHELL =================
    shell_parser = root.add_parser(
        "shell",
        help="Start interactive shell"
    )
    shell_parser.set_defaults(
        func=lambda _args: start_shell(parser)
    )

    # ================= SYSTEM =================
    system_parser = root.add_parser("system", help="System commands")
    system_sub = system_parser.add_subparsers(dest="action", required=True)

    init_parser = system_sub.add_parser("init")
    init_parser.add_argument("--seed", action="store_true")
    init_parser.set_defaults(func=system.init_db)

    # ================= MEMBER =================
    member_parser = root.add_parser("member", help="Member management")
    member_sub = member_parser.add_subparsers(dest="action", required=True)

    member_add = member_sub.add_parser("add")
    member_add.add_argument("first_name")
    member_add.add_argument("last_name")
    member_add.add_argument("email")
    member_add.set_defaults(func=member.add)
    
    member_list = member_sub.add_parser("list")
    member_list.set_defaults(func=member.list_)

    member_show = member_sub.add_parser("show")
    member_show.add_argument("member_id")
    member_show.set_defaults(func=member.show)
    
    member_update = member_sub.add_parser(
    "update",
    help="Update member information"
    )

    member_update.add_argument("member_id", type=int)

    member_update.add_argument("--first", dest="first_name")
    member_update.add_argument("--last", dest="last_name")
    member_update.add_argument("--email")
    member_update.add_argument("--phone")

    member_update.set_defaults(func=member.update)
    
    # deactivate
    member_deactivate = member_sub.add_parser(
        "deactivate",
        help="Deactivate a member (soft delete)"
    )
    member_deactivate.add_argument("member_id", type=int)
    member_deactivate.set_defaults(func=member.deactivate)

    # activate
    member_activate = member_sub.add_parser(
        "activate",
        help="Activate a member"
    )
    member_activate.add_argument("member_id", type=int)
    member_activate.set_defaults(func=member.activate)

    # ================= LOAN =================
    loan_parser = root.add_parser("loan", help="Loan operations")
    loan_sub = loan_parser.add_subparsers(dest="action", required=True)

    loan_borrow = loan_sub.add_parser("borrow")
    loan_borrow.add_argument("member_id", type=int)
    loan_borrow.add_argument("copy_id", type=int)
    loan_borrow.set_defaults(func=loan.borrow)

    loan_return = loan_sub.add_parser("return")
    loan_return.add_argument("loan_id", type=int)
    loan_return.set_defaults(func=loan.return_)
    
    loan_show = loan_sub.add_parser(
        "show",
        help="Shows a loan"
    )
    loan_show.add_argument("loan_id", type=int)
    loan_show.set_defaults(func=loan.show)
    
    loan_list = loan_sub.add_parser(
        "list",
        help="List loans"
    )

    loan_list.add_argument("--active", action="store_true")
    loan_list.add_argument("--overdue", action="store_true")
    loan_list.add_argument("--member", type=int,dest="member_id")

    loan_list.set_defaults(func=loan.list_)
    
    # ================= book =================
    book_parser = root.add_parser("book", help="Book operations")
    book_sub = book_parser.add_subparsers(dest="action", required=True)
    
    book_list = book_sub.add_parser(
        "list",
        help="List loans"
    )
    book_list.set_defaults(func=book.list_)

    # ================= SEARCH =================
    search_parser = root.add_parser("search", help="Search operations")
    search_parser.add_argument(
        "-c", "--contains",
        action="store_true",
        help="Search for records containing the specified value"
    )
    search_parser.add_argument(
        "-e", "--equals",
        action="store_true",
        help="Search for records equal to the specified value"
    )
    search_parser.add_argument("table")
    search_parser.add_argument("field")
    search_parser.add_argument("value")
    search_parser.set_defaults(func=search.handle_search)

    return parser
