from django.contrib import admin
from .models import *

admin.site.register(Profile)
admin.site.register(Address)
admin.site.register(OTP)
admin.site.register(User)
admin.site.register(ProductReview)

admin.site.register(Coupon)
admin.site.register(Offer)
admin.site.register(Order)
admin.site.register(OrderItem)
admin.site.register(Cart)
admin.site.register(CartItem)
admin.site.register(Wishlist)
admin.site.register(WishlistItem)
admin.site.register(Transaction)

admin.site.register(Category)
admin.site.register(SubCategory)
admin.site.register(Product)
admin.site.register(ProductVariant)