from models.member import Member
from repositories.member_repository import MemberRepository


def add(args):
    """Add a new library member."""
    member = Member(
        first_name=args.first_name,
        last_name=args.last_name,
        email=args.email,
        status="Active"
    )

    saved = MemberRepository.add(member)

    print(
        f"Member added | "
        f"ID={saved.member_id} | "
        f"{saved.first_name} {saved.last_name}"
    )

def list_(args):
    members = MemberRepository.list_all()
    for member in members:
        print(member)

def show(args):
    member = MemberRepository.get_by_id(args.member_id)
    if not member:
        print(f"Member with ID {args.member_id} not found")
        return
    print(member)

def update(args):
    member = MemberRepository.get_by_id(args.member_id)

    if not member:
        print(f"Member with ID {args.member_id} not found")
        return

    updated = False

    if args.first_name:
        member.first_name = args.first_name
        updated = True

    if args.last_name:
        member.last_name = args.last_name
        updated = True

    if args.email:
        member.email = args.email
        updated = True

    if args.phone:
        member.phone = args.phone
        updated = True

    if not updated:
        print("Nothing to update")
        return

    MemberRepository.update(member)

    print(f"Member {member.member_id} updated successfully")


def deactivate(args):
    member = MemberRepository.get_by_id(args.member_id)

    if not member:
        print(f"Member with ID {args.member_id} not found")
        return

    if member.status == "Inactive":
        print("Member is already inactive")
        return

    MemberRepository.deactivate(args.member_id)
    print(f"Member {args.member_id} deactivated")


def activate(args):
    member = MemberRepository.get_by_id(args.member_id)

    if not member:
        print(f"Member with ID {args.member_id} not found")
        return

    if member.status == "Active":
        print("Member is already active")
        return

    MemberRepository.activate(args.member_id)
    print(f"Member {args.member_id} activated")