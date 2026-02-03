from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import CartItem
from products.models import Book
from django.contrib import messages

@login_required
def cart_detail(request):
    cart_items = CartItem.objects.filter(user=request.user)
    total = sum(item.total_price for item in cart_items)
    return render(request, 'cart/cart_detail.html', {'cart_items': cart_items, 'total': total})

@login_required
def add_to_cart(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    if book.stock <= 0:
        messages.error(request, "Book is out of stock.")
        return redirect('product_list')
    
    quantity = int(request.POST.get('quantity', 1))
    
    cart_item, created = CartItem.objects.get_or_create(user=request.user, book=book)
    if not created:
        new_quantity = cart_item.quantity + quantity
        if new_quantity > book.stock:
            messages.error(request, f"Cannot add more than {book.stock} items to cart.")
            cart_item.quantity = book.stock
        else:
            cart_item.quantity = new_quantity
    else:
        if quantity > book.stock:
            messages.error(request, f"Cannot add more than {book.stock} items to cart.")
            cart_item.quantity = book.stock
        else:
            cart_item.quantity = quantity
    
    cart_item.save()
    messages.success(request, f"Added {book.title} to your cart.")
    return redirect('cart_detail')

@login_required
def update_cart_item(request, item_id):
    cart_item = get_object_or_404(CartItem, id=item_id, user=request.user)
    action = request.POST.get('action')
    if action == 'increase':
        if cart_item.quantity < cart_item.book.stock:
            cart_item.quantity += 1
            cart_item.save()
        else:
            messages.error(request, "Insufficient stock.")
    elif action == 'decrease':
        if cart_item.quantity > 1:
            cart_item.quantity -= 1
            cart_item.save()
    return redirect('cart_detail')

@login_required
def remove_from_cart(request, item_id):
    cart_item = get_object_or_404(CartItem, id=item_id, user=request.user)
    cart_item.delete()
    messages.success(request, "Item removed from cart.")
    return redirect('cart_detail')
