def shipping_serializer(shipping) -> dict:

    activity_id = str(shipping["activity_id"]) if "activity_id" in shipping else ""

    return {
        "title": str(shipping["title"]),
        "text": str(shipping["text"]),
        "id": str(shipping["_id"]),
        "latitude_start": float(shipping["latitude_start"]),
        "longitude_start": float(shipping["longitude_start"]),
        "latitude_end": float(shipping["latitude_end"]),
        "longitude_end": float(shipping["longitude_end"]),
        "time": str(shipping["time"]),
        "state": str(shipping["state"]),
        "activity_id": activity_id,
    }


def multiple_shippings_serializer(shippings) -> list:
    return [shipping_serializer(shipping) for shipping in shippings]
