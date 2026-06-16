from service.models import Location, SearchLog
from service.utils import check_location_in_db, fetch_external_location


def search_location(query):
    location = check_location_in_db(query)
    if location:
        SearchLog.objects.create(query=query, status='FOUND')
        return location, 200
    
    external = fetch_external_location(query)
    if external:
        location = Location.objects.create(**external)
        SearchLog.objects.create(query=query, status="FOUND")
        return location, 200
    
    SearchLog.objects.create(query=query, status="NOT_FOUND")
    return None, 404
