
members = []
next_member_id = 1



def register_member(name, email):
    global next_member_id

    if not name or not email:
        return False

    normalized_email = email.strip().lower()

    if any(
        member["email"].strip().lower() == normalized_email
        for member in members
    ):
        return False

    member = {
        "id": next_member_id,
        "name": name,
        "email": normalized_email
    }

    members.append(member)
    next_member_id += 1

    return True



def get_all_members():
    return members


def search_member(name):
    return [
        member for member in members
        if name.lower() in member["name"].lower()
    ]


def update_member(member_id, new_name, new_email):
    for member in members:
        if member["id"] == member_id:

            if not new_name or not new_email:
                return False

            if any(
                m["email"] == new_email and m["id"] != member_id
                for m in members
            ):
                return False

            member["name"] = new_name
            member["email"] = new_email

            return True

    return False


def delete_member(member_id):
    for member in members:
        if member["id"] == member_id:
            members.remove(member)
            return True

    return False
