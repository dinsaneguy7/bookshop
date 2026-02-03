from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import user_passes_test
from products.models import Book
from orders.models import Order, OrderItem
from cart.models import CartItem
from django.contrib import messages
from .forms import BookForm
from django.utils.translation import gettext_lazy as _

def admin_required(user):
    return user.is_staff or user.is_superuser

@user_passes_test(admin_required)
def dashboard_home(request):
    total_books = Book.objects.count()
    total_orders = Order.objects.count()
    pending_orders = Order.objects.filter(status='Pending').count()
    total_carts = CartItem.objects.values('user').distinct().count()
    context = {
        'total_books': total_books,
        'total_orders': total_orders,
        'pending_orders': pending_orders,
        'total_carts': total_carts,
    }
    return render(request, 'dashboard/home.html', context)

# Book Management
@user_passes_test(admin_required)
def dashboard_books(request):
    books = Book.objects.all()
    return render(request, 'dashboard/books.html', {'books': books})

@user_passes_test(admin_required)
def book_add(request):
    if request.method == 'POST':
        form = BookForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, _("Book added successfully."))
            return redirect('product_list')
    else:
        form = BookForm()
    return render(request, 'dashboard/book_form.html', {'form': form, 'title': _('Add Book')})

@user_passes_test(admin_required)
def book_edit(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if request.method == 'POST':
        form = BookForm(request.POST, request.FILES, instance=book)
        if form.is_valid():
            form.save()
            messages.success(request, _("Book updated successfully."))
            return redirect('product_list')
    else:
        form = BookForm(instance=book)
    return render(request, 'dashboard/book_form.html', {'form': form, 'title': _('Edit Book')})

@user_passes_test(admin_required)
def book_delete(request, pk):
    book = get_object_or_404(Book, pk=pk)
    book.delete()
    messages.success(request, _("Book deleted successfully."))
    return redirect('product_list')

# Order Management
@user_passes_test(admin_required)
def dashboard_orders(request):
    orders = Order.objects.all().order_by('-created_at')
    return render(request, 'dashboard/orders.html', {'orders': orders})

@user_passes_test(admin_required)
def dashboard_order_detail(request, pk):
    order = get_object_or_404(Order, pk=pk)
    return render(request, 'dashboard/order_detail.html', {'order': order})

@user_passes_test(admin_required)
def order_delete(request, pk):
    order = get_object_or_404(Order, pk=pk)
    order_id = order.id
    order.delete()
    messages.success(request, _("Order #%(order_id)s has been removed.") % {'order_id': order_id})
    return redirect('dashboard_orders')

@user_passes_test(admin_required)
def order_action(request, pk, action):
    order = get_object_or_404(Order, pk=pk)
    
    if order.status == 'Completed':
        messages.error(request, _("Cannot modify a completed order."))
        return redirect('dashboard_order_detail', pk=pk)

    if action == 'approve':
        # Check stock for all items
        for item in order.items.all():
            if item.book.stock < item.quantity:
                messages.error(request, _("Insufficient stock for %(title)s.") % {'title': item.book.title})
                return redirect('dashboard_order_detail', pk=pk)
        
        # Reduce stock
        for item in order.items.all():
            item.book.stock -= item.quantity
            item.book.save()
        
        order.status = 'Approved'
        messages.success(request, "Order approved and stock reduced.")
        
    elif action == 'reject':
        order.status = 'Rejected'
        messages.success(request, "Order rejected.")
        
    elif action == 'complete':
        order.status = 'Completed'
        messages.success(request, "Order marked as completed.")
        
    order.save()
    return redirect('dashboard_order_detail', pk=pk)

@user_passes_test(admin_required)
def dashboard_carts(request):
    # View all active cart items grouped by user
    from django.contrib.auth.models import User
    users_with_carts = User.objects.filter(cartitem__isnull=False).distinct()
    carts_data = []
    for user in users_with_carts:
        items = CartItem.objects.filter(user=user)
        total = sum(item.total_price for item in items)
        carts_data.append({
            'user': user,
            'items': items,
            'total': total
        })
    return render(request, 'dashboard/carts.html', {'carts': carts_data})

@user_passes_test(admin_required)
def admin_remove_cart_item(request, item_id):
    cart_item = get_object_or_404(CartItem, id=item_id)
    user_name = cart_item.user.username
    book_title = cart_item.book.title
    cart_item.delete()
    messages.success(request, f"Removed {book_title} from {user_name}'s cart.")
    return redirect('dashboard_carts')
