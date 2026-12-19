from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from items.models import Item
from django.db.models import Count


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def itens_status(request):
    total = Item.objects.count()
    perdidos = Item.objects.filter(tipo='perdido').count()
    encontrados = Item.objects.filter(tipo='encontrado').count()
    itens_por_tipo = {
        'perdido': perdidos,
        'encontrado': encontrados
    }
    return Response({
        'total': total,
        'perdidos': perdidos,
        'encontrados': encontrados,
        'itens_por_tipo': itens_por_tipo
    })

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def itens_categoria(request):
    queryset = Item.objects.values('categoria').annotate(count=Count('id'))
    data = {item['categoria']: item['count'] for item in queryset}
    return Response(data)

class DashboardView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        total_items = Item.objects.count()

        total_perdidos = Item.objects.filter(
            tipo='perdido'
        ).count()

        total_encontrados = Item.objects.filter(
            tipo='encontrado'
        ).count()

        total_recuperados = Item.objects.filter(
            status='recuperado'
        ).count()

        total_pendentes = Item.objects.filter(
            status='pendente'
        ).count()

        data = {
            'total_items': total_items,
            'total_perdidos': total_perdidos,
            'total_encontrados': total_encontrados,
            'total_recuperados': total_recuperados,
            'total_pendentes': total_pendentes,
        }

        return Response(data)