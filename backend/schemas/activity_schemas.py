def activity_serializer(activity) -> dict:
    wood = activity.get("wood")
    wood_type = wood["type"] if wood and "type" in wood else ""
    wood_amount = wood["amount"] if wood and "amount" in wood else 0.0
    wood_length = wood["average_length"] if wood and "average_length" in wood else 0.0
    wood_quality = wood["quality"] if wood and "quality" in wood else ""

    subpage_link = str(activity["subpage_link"]) if "subpage_link" in activity else ""

    deviation = activity["deviation"] if "deviation" in activity else 0.0

    division_id = str(activity["division_id"]) if "division_id" in activity else ""

    return {
        "title": str(activity["title"]),
        "text": str(activity["text"]),
        "id": str(activity["_id"]),
        "latitude": float(activity["latitude"]),
        "longitude": float(activity["longitude"]),
        "deviation": deviation,
        "wood": {
            "type": wood_type,
            "amount": wood_amount,
            "average_length": wood_length,
            "quality": wood_quality,
        },
        "user_id": str(activity["user_id"]),
        "state": str(activity["state"]),
        "time": str(activity["time"]),
        "subpage_link": subpage_link,
        "division_id": division_id,
    }


def activities_serializer(activities) -> list:
    return [activity_serializer(activity) for activity in activities]
