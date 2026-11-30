from rest_framework.views import APIView
from rest_framework.response import Response


class ApiShopView(APIView):
    def get(self, request):
        return Response({'message': 'Api work!'})