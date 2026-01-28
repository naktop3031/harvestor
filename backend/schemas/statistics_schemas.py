def statistics_serializer(statistics) -> dict:
    return {
        "id": str(statistics["_id"]),
        "harvested_trees": int(statistics["harvested_trees"]),
        "number_of_worked_hours": float(statistics["number_of_worked_hours"]),
        "keycloak_id": str(statistics["keycloak_id"]),
    }

def multiple_statistics_serializer(multiple_statistics) -> list:
    return [statistics_serializer(statistics) for statistics in multiple_statistics]