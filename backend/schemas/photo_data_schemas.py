def photo_serializer(photo) -> dict:
    return {
        "id": str(photo["_id"]),
        "volume": int(photo["volume"]),
        "length": int(photo["length"]),
        "type": str(photo["type"]),
        "timestamp": str(photo["timestamp"]),
        "lat": float(photo["lat"]),
        "long": float(photo["long"]),
        "accuracy": float(photo["accuracy"]),
    }


def photos_serializer(photos) -> list:
    return [photo_serializer(photo) for photo in photos]