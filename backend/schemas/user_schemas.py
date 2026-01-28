def user_serializer(user) -> dict:
    if user is None:
        return {}

    return {
        "id": user["_id"],
        "first_name": str(user["first_name"]),
        "last_name": str(user["last_name"]),
        "mail": str(user["mail"]),
    }


def users_serializer(users) -> list:
    if users is None:
        return []
    return [user_serializer(user) for user in users]