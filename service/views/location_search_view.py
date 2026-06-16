from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from service.constants import ResponseMessage
from service.serializers import LocationSerializer
from service.services import search_location


class LocationSearchView(APIView):
    def get(self, request):
        query = request.query_params.get('query','').strip()
        if not query:
            return Response(
                {
                    "success": False,
                    "message": ResponseMessage.QUERY_REQUIRE
                },
                status=status.HTTP_400_BAD_REQUEST
            )
        location, status_code = search_location(query)

        if location:
            serializer = LocationSerializer(location)
            return Response(
                {
                    "success": True,
                    "data":serializer.data
                },
                status=status_code
            )
        return Response(
            {
                "success": False,
                "message": ResponseMessage.LOCATION_NOT_FOUND
            },
            status=status.HTTP_404_NOT_FOUND
        )
