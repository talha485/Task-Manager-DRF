import django_filters
from .models import Manager
class ManagerFilter(django_filters.FilterSet):
    price_lte = django_filters.NumberFilter(field_name='price', lookup_expr='lte')
    price_gte = django_filters.NumberFilter(field_name='price', lookup_expr='gte')
    user = django_filters.CharFilter(field_name='user', lookup_expr='icontains')
    project = django_filters.CharFilter(field_name='project', lookup_expr='icontains')
    status = django_filters.CharFilter(field_name='status', lookup_expr='icontains')

    class Meta:
        model = Manager
        fields = ('user','project','price','price_lte','price_gte','priority','status')

