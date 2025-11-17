from rest_framework import viewsets, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from django_filters.rest_framework import DjangoFilterBackend
from .models import Item
from .serializers import ItemSerializer, ItemCreateSerializer
from .tasks import process_item_async

class ItemViewSet(viewsets.ModelViewSet):
    queryset = Item.objects.filter(is_active=True)
    serializer_class = ItemSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['is_published', 'owner']
    search_fields = ['title', 'description']
    ordering_fields = ['created_at', 'price', 'title']

    def get_serializer_class(self):
        if self.action in ['create', 'update', 'partial_update']:
            return ItemCreateSerializer
        return ItemSerializer

    def get_queryset(self):
        queryset = super().get_queryset()
        if self.action == 'list':
            # Public can only see published items
            if not self.request.user.is_authenticated:
                queryset = queryset.filter(is_published=True)
        return queryset

    @action(detail=True, methods=['post'], permission_classes=[IsAuthenticatedOrReadOnly])
    def process(self, request, pk=None):
        """Trigger async processing for this item"""
        item = self.get_object()
        if hasattr(process_item_async, 'delay'):
            process_item_async.delay(item.id)
            return Response({'status': 'Processing started'})
        return Response({'status': 'Celery not configured'})