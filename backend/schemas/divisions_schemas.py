def divisions_serializer(divisions) -> dict:
    return {
        "id": str(divisions["_id"]),
        "name": str(divisions["name"]),
        "description": str(divisions["description"]),
        "list_id_users": divisions["list_id_users"],
    }

def multiple_divisions_serializer(multiple_divisions) -> list:
    return [divisions_serializer(divisions) for divisions in multiple_divisions]