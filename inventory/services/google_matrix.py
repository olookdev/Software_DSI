import requests
from django.conf import settings

ROUTES_MATRIX_URL = "https://routes.googleapis.com/distanceMatrix/v2:computeRouteMatrix"
BLOCK_SIZE = 25


class Percetakan:
    def __init__(self):
        self.google_place_id = getattr(settings, "PERCETAKAN_PLACE_ID", None)
        self.latitude = repr(float(settings.PERCETAKAN_LATITUDE))
        self.longitude = repr(float(settings.PERCETAKAN_LONGITUDE))


def _build_waypoint(pengiriman):
    if pengiriman.google_place_id:
        return {"waypoint": {"placeId": pengiriman.google_place_id}}
    return {
        "waypoint": {
            "location": {
                "latLng": {
                    "latitude": float(pengiriman.latitude),
                    "longitude": float(pengiriman.longitude),
                }
            }
        }
    }


def _chunked(lst, size):
    for i in range(0, len(lst), size):
        yield lst[i : i + size]


def _get_distance_matrix(full_points):
    n = len(full_points)
    distance_matrix = [[0] * n for _ in range(n)]

    waypoints = [_build_waypoint(point) for point in full_points]
    indexed = list(enumerate(waypoints))

    headers = {
        "Content-Type": "application/json",
        "X-Goog-Api-Key": settings.GOOGLE_MAPS_API_KEY,
        "X-Goog-FieldMask": "originIndex,destinationIndex,status,condition,distanceMeters,duration",
    }

    for origin_block in _chunked(indexed, BLOCK_SIZE):
        origin_indices, origin_wp = zip(*origin_block)
        for dest_block in _chunked(indexed, BLOCK_SIZE):
            dest_indices, dest_wp = zip(*dest_block)

            payload = {
                "origins": list(origin_wp),
                "destinations": list(dest_wp),
                "travelMode": "DRIVE",
                "routingPreference": "TRAFFIC_AWARE",
            }

            response = requests.post(
                ROUTES_MATRIX_URL, json=payload, headers=headers, timeout=30
            )

            response.raise_for_status()
            elements = response.json()

            for element in elements:
                if element.get("condition") != "ROUTE_EXISTS":
                    continue
                status = element.get("status", {})
                if status.get("code"):
                    continue

                oi = origin_indices[element["originIndex"]]
                di = dest_indices[element["destinationIndex"]]

                distance_matrix[oi][di] = element.get("distanceMeters", 0)

    return distance_matrix


def get_distance_matrix_with_percetakan(pengiriman_list):
    percetakan = Percetakan()
    full_points = [percetakan] + list(pengiriman_list)
    distance_matrix = _get_distance_matrix(full_points)
    return distance_matrix, full_points
