from service.external_data import EXTERNAL_DATA
from service.models import Location


def check_location_in_db(query):
    return Location.objects.filter(name__iexact=query).first()

def fetch_external_location(query):
    for location in  EXTERNAL_DATA:
        if location["name"].lower() == query.lower():
            return location
    return None
