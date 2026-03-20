from rest_framework.routers import DefaultRouter
from .views import ManagerViewSet
router = DefaultRouter()
router.register('tasks', ManagerViewSet)
urlpatterns = router.urls