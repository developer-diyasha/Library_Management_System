"""Member actions: add, view and delete library members."""
from book import ask
from database import save_members


def add_member(members):
    member_id = ask("Member ID: ")
    if member_id in members:
        print("This member ID already exists.")
        return
    members[member_id] = {"name": ask("Name: "), "phone": ask("Phone: ")}
    save_members(members)
    print("Member added.")


def view_members(members, books):
    if not members:
        print("No members found.")
    for member_id, member in members.items():
        count = sum(1 for b in books.values() if b["issued_to"] == member_id)
        print(f"ID: {member_id} | {member['name']} | Phone: {member['phone']} | Books issued: {count}")


def delete_member(members, books):
    member_id = ask("Member ID: ")
    if member_id not in members:
        print("Member not found.")
        return
    if any(b["issued_to"] == member_id for b in books.values()):
        print("This member still has books. Return them first.")
        return
    del members[member_id]
    save_members(members)
    print("Member deleted.")