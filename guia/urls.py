from django.contrib import admin
from django.urls import path, include, re_path, reverse
from post.views import PostViewSet
from classified.views import ClassifiedViewSet
from address.views import *
from commerce.views import *
from guia_services.views import SurnameViewSet, BussViewSet, TempViewSet
from advertising.views import AdvertisingViewSet
from rest_framework import routers
from django.conf import settings
from django.conf.urls.static import static
from django.views.static import serve
from contact.views import ContactView


router = routers.DefaultRouter()
router.register('posts', PostViewSet, basename='Posts')
router.register('classifieds', ClassifiedViewSet, basename='Classifieds')
router.register('address', AddressViewSet, basename='Address')
router.register('subscriber', SubscriberViewSet, basename='Subscriber')
router.register('city', CityViewSet, basename='City')
router.register('commerce', CommerceViewSet, basename='Commerce')
router.register('commerce_alf', CommerceAlphabeticalViewSet, basename='Commerce_Alf')
router.register('address_subscriber_alf', AddressSubscriberAlphabeticalViewSet, basename='Address_Subscriber_Alf')
router.register('subscriber_address_alf', SubscriberAddressAlphabeticalViewSet, basename='Subscriber_Address_Alf')
router.register('address_subscriber', AddressSubscriberViewSet, basename='Address_Subscriber')
router.register('subscriber_address', SubscriberAddressViewSet, basename='Subscriber_Address')
router.register('surneme', SurnameViewSet, basename='Surneme')
router.register('buss', BussViewSet, basename='Buss')
router.register('advertising', AdvertisingViewSet, basename='Advertising')
router.register('contact', ContactView, basename='Contact')
router.register('wheater', TempViewSet, basename='Wheater')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include(router.urls)),
    path('ckeditor/', include('ckeditor_uploader.urls')),
]