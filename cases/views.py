from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from datetime import date
from .models import Case
from .serializers import CaseSerializer
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def today_cases(request):
    today = date.today()
    advocate = request.user

    cases = Case.objects.filter(
        advocate=advocate,
        case_date=today
    )

    serializer = CaseSerializer(cases, many=True)
    return Response(serializer.data)
