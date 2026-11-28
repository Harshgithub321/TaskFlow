





from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('signup/', views.signup, name='signup'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),

    path('board/<int:board_id>/', views.board_detail, name='board_detail'),
    path('board/<int:board_id>/add-member/', views.add_member, name='add_member'),

    path('board/<int:board_id>/ai-summary/', views.ai_board_summary, name='ai_board_summary'),

    path('move-card/<int:card_id>/', views.move_card, name='move_card'),
    path('delete-card/<int:card_id>/', views.delete_card, name='delete_card'),
    path('delete-list/<int:list_id>/', views.delete_list, name='delete_list'),
    path('edit-card/<int:card_id>/', views.edit_card, name='edit_card'),
]
