from rest_framework import viewsets, permissions
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.exceptions import PermissionDenied
from django.db.models import Count
from .models import Item, Observation
from .serializers import ItemSerializer, ObservationSerializer
from rest_framework.parsers import MultiPartParser, FormParser

class ItemViewSet(viewsets.ModelViewSet):
    queryset = Item.objects.all()
    serializer_class = ItemSerializer
    permission_classes = [IsAuthenticated]
    parser_classes = [MultiPartParser, FormParser]

    def get_queryset(self):
        queryset = super().get_queryset()
        tipo = self.request.query_params.get('tipo')
        local = self.request.query_params.get('local')
        status = self.request.query_params.get('status')
        categoria = self.request.query_params.get('categoria')

        if status:
            queryset = queryset.filter(status=status)

        if tipo:
            queryset = queryset.filter(tipo=tipo)

        if local:
            queryset = queryset.filter(local__icontains=local)
            
        if categoria:
            queryset = queryset.filter(categoria=categoria)

        return queryset

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    # só dono ou admin pode atualizar/excluir
    def perform_update(self, serializer):
        if self.request.user != serializer.instance.user and not self.request.user.is_superuser:
            raise PermissionDenied("Você não pode alterar este item.")
        serializer.save()

    def perform_destroy(self, instance):
        if self.request.user != instance.user and not self.request.user.is_superuser:
            raise PermissionDenied("Você não pode deletar este item.")
        instance.delete()

class ObservationViewSet(viewsets.ModelViewSet):
    serializer_class = ObservationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        item_id = self.kwargs['item_pk'] #.get('item_pk')
        return Observation.objects.filter(item_id=item_id)

    def perform_create(self, serializer):
        item_id = self.kwargs['item_pk'] #.get('item_pk')
        serializer.save(criada_por=self.request.user, item_id=item_id)


class ItensStatusView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        # contagem por status
        status_count = Item.objects.values('status').annotate(total=Count('id'))
        data = {s['status']: s['total'] for s in status_count}
        return Response(data)


class ItensCategoriaView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        # contagem por categoria
        categoria_count = Item.objects.values('categoria').annotate(total=Count('id'))
        data = {c['categoria']: c['total'] for c in categoria_count}
        return Response(data)


class UltimosItensView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        limit = int(request.GET.get('limit', 5))
        itens = Item.objects.order_by('-data')[:limit]
        data = [{
            "id": i.id,
            "titulo": i.titulo,
            "tipo": i.tipo,
            "status": i.status,
            "data": i.data
        } for i in itens]
        return Response(data)


class UltimasObservacoesView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        limit = int(request.GET.get('limit', 5))
        obs = Observation.objects.order_by('-criada_em')[:limit]
        data = [{
            "id": o.id,
            "item": o.item.id,
            "descricao": o.descricao,
            "criada_por": o.criada_por.username,
            "criada_em": o.criada_em
        } for o in obs]
        return Response(data)
    
