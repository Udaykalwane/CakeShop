from django.urls import path
from django.contrib.auth import views as auth_views
from django.views.generic import TemplateView
from . import views

# App name for namespacing
app_name = 'store'

urlpatterns = [
    # Home & Search
    path('', views.home, name='home'),
    path('search/', views.search_cakes, name='search_cakes'),
    
    # Product routes
    path('product/<int:id>/', views.product_detail, name='product_detail'),
    path('product/<slug:slug>/', views.product_detail_slug, name='product_detail_slug'),
    path('category/<int:category_id>/', views.category_products, name='category_products'),
    
    # Cart routes
    path('cart/', views.cart, name='cart'),

    # REAL cart routes
    path('cart/add/<int:id>/', views.add_cart, name='add_cart'),
    path('cart/add/<int:id>/<int:quantity>/', views.add_cart_quantity, name='add_cart_quantity'),
    path('cart/update/<int:id>/', views.update_cart_item, name='update_cart_item'),
    path('cart/remove/<int:id>/', views.remove_item, name='remove_item'),
    path('cart/increase/<int:id>/', views.increase_qty, name='increase_qty'),
    path('cart/decrease/<int:id>/', views.decrease_qty, name='decrease_qty'),
    path('cart/count/', views.get_cart_count, name='cart_count'),
    path('cart/save-for-later/<int:id>/', views.save_for_later, name='save_for_later'),

    # Compatibility route (fix for /add/2/ error)
    path('add/<int:id>/', views.add_cart),

    # Checkout routes
    path('checkout/', views.checkout, name='checkout'),
    path('checkout/success/', views.success, name='success'),
    path('checkout/apply-promo/', views.apply_promo, name='apply_promo'),
    path('checkout/validate/', views.validate_checkout, name='validate_checkout'),
    
    # Order routes
    path('orders/', views.order_history, name='order_history'),
    path('order/<int:id>/', views.order_detail, name='order_detail'),
    path('order/<int:id>/track/', views.track_order, name='track_order'),
    path('order/<int:id>/cancel/', views.cancel_order, name='cancel_order'),
    path('order/<int:id>/invoice/', views.download_invoice, name='download_invoice'),
    
    # Authentication routes
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('signup/', views.signup, name='signup'),
    
    # Alternative auth if you want to use Django's built-in views
    path('auth/login/', auth_views.LoginView.as_view(
        template_name='login.html',
        redirect_authenticated_user=True
    ), name='auth_login'),
    
    path('auth/logout/', auth_views.LogoutView.as_view(
        next_page='store:home'
    ), name='auth_logout'),
    
    path('auth/password-reset/', 
         auth_views.PasswordResetView.as_view(
             template_name='password_reset.html',
             email_template_name='password_reset_email.html',
             subject_template_name='password_reset_subject.txt'
         ), name='password_reset'),
    
    path('auth/password-reset/done/',
         auth_views.PasswordResetDoneView.as_view(
             template_name='password_reset_done.html'
         ), name='password_reset_done'),
    
    path('auth/password-reset/<uidb64>/<token>/',
         auth_views.PasswordResetConfirmView.as_view(
             template_name='password_reset_confirm.html'
         ), name='password_reset_confirm'),
    
    path('auth/password-reset/complete/',
         auth_views.PasswordResetCompleteView.as_view(
             template_name='password_reset_complete.html'
         ), name='password_reset_complete'),
    
    path('auth/password-change/', 
         auth_views.PasswordChangeView.as_view(
             template_name='password_change.html',
             success_url='/auth/password-change/done/'
         ), name='password_change'),
    
    path('auth/password-change/done/',
         auth_views.PasswordChangeDoneView.as_view(
             template_name='password_change_done.html'
         ), name='password_change_done'),
    
    # User profile routes
    path('profile/', views.profile, name='profile'),
    path('profile/edit/', views.edit_profile, name='edit_profile'),
    path('profile/addresses/', views.manage_addresses, name='manage_addresses'),
    path('profile/address/add/', views.add_address, name='add_address'),
    path('profile/address/edit/<int:id>/', views.edit_address, name='edit_address'),
    path('profile/address/delete/<int:id>/', views.delete_address, name='delete_address'),
    path('profile/wishlist/', views.wishlist, name='wishlist'),
    path('profile/wishlist/add/<int:id>/', views.add_to_wishlist, name='add_to_wishlist'),
    path('profile/wishlist/remove/<int:id>/', views.remove_from_wishlist, name='remove_from_wishlist'),
    
    # API routes (for AJAX requests)
    path('api/cart/', views.api_cart, name='api_cart'),
    path('api/cart/add/', views.api_add_to_cart, name='api_add_to_cart'),
    path('api/cart/update/', views.api_update_cart, name='api_update_cart'),
    path('api/cart/remove/', views.api_remove_from_cart, name='api_remove_from_cart'),
    path('api/products/', views.api_products, name='api_products'),
    path('api/product/<int:id>/', views.api_product_detail, name='api_product_detail'),
    path('api/categories/', views.api_categories, name='api_categories'),
    path('api/checkout/', views.api_checkout, name='api_checkout'),
    
    # Static pages
    path('about/', TemplateView.as_view(template_name='about.html'), name='about'),
    path('contact/', views.contact, name='contact'),
    path('faq/', TemplateView.as_view(template_name='faq.html'), name='faq'),
    path('terms/', TemplateView.as_view(template_name='terms.html'), name='terms'),
    path('privacy/', TemplateView.as_view(template_name='privacy.html'), name='privacy'),
    path('shipping/', TemplateView.as_view(template_name='shipping.html'), name='shipping'),
    path('returns/', TemplateView.as_view(template_name='returns.html'), name='returns'),
    
    # Blog/News
    path('blog/', views.blog_list, name='blog_list'),
    path('blog/<slug:slug>/', views.blog_detail, name='blog_detail'),
    
    # Offers
    path('offers/', views.offers, name='offers'),
    path('offers/<slug:slug>/', views.offer_detail, name='offer_detail'),
    
    # Reviews
    path('review/add/<int:product_id>/', views.add_review, name='add_review'),
    path('review/edit/<int:id>/', views.edit_review, name='edit_review'),
    path('review/delete/<int:id>/', views.delete_review, name='delete_review'),
    
    # Testimonials
    path('testimonials/', views.testimonials, name='testimonials'),
    path('testimonial/add/', views.add_testimonial, name='add_testimonial'),
    
    # Newsletter
    path('newsletter/subscribe/', views.newsletter_subscribe, name='newsletter_subscribe'),
    path('newsletter/unsubscribe/', views.newsletter_unsubscribe, name='newsletter_unsubscribe'),
    path('newsletter/confirm/<str:token>/', views.newsletter_confirm, name='newsletter_confirm'),
    
    # SEO
    path('sitemap.xml/', views.sitemap, name='sitemap'),
    path('robots.txt/', TemplateView.as_view(template_name='robots.txt', content_type='text/plain'), name='robots'),
]

# Error handlers
handler404 = 'store.views.custom_404'
handler500 = 'store.views.custom_500'
handler403 = 'store.views.custom_403'
handler400 = 'store.views.custom_400'