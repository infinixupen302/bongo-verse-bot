from src.sheets import find_member, get_all_members

members = get_all_members()

print(f"Total members: {len(members)}")

if members:
    first_id = members[0]["ID"]

    print("\nTesting member lookup:")
    print(find_member(first_id))