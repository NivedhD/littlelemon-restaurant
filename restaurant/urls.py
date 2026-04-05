from django.urls import path, include

from . import views

from rest_framework.routers import DefaultRouter

router: DefaultRouter = DefaultRouter()
router.register(r'tables', views.BookingViewSet)

urlpatterns = [
    path('', views.index, name='home'),
    path('about/', views.about, name="about"),
    path('menu/', views.menu, name='menu'), 
    path('menu/<int:pk>', views.menu_item, name='menu_item_page'),
    path('reservations/', views.reservations, name="bookings"),
    path('bookings-api/', views.bookings_api, name='bookings_api'),
    path('bookings-api/cancel/<int:pk>/', views.cancel_booking, name='cancel_booking'),
    path('book/', views.book, name='book'),

    # API endpoints
    path('api/menu/', views.MenuItemsView.as_view()),
    path('api/menu/<int:pk>', views.SingleMenuItemView.as_view(), name='menu_item'),
    path('booking/', include(router.urls)),
]


