from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify
from datetime import datetime
import os

app = Flask(__name__)
app.secret_key = 'trixel_secret_key_2026'

# Database simulasi
users = {
    'admin': {'password': '1', 'role': 'seller', 'name': 'Admin TRIXEL'},
    'buyer1': {'password': '123', 'role': 'buyer', 'name': 'John Doe'},
    'buyer2': {'password': '123', 'role': 'buyer', 'name': 'Jane Smith'}
}

# Data buku populer Indonesia
books = [
    {
        'id': 1,
        'title': 'Algoritma dan Pemrograman',
        'author': 'Rinaldi Munir',
        'publisher': 'Informatika Bandung',
        'isbn': '978-979-756-011-2',
        'price': 125000,
        'stock': 15,
        'category': 'Komputer',
        'condition': 'Baru',
        'rating': 4.8,
        'reviews': 124,
        'image': 'https://images.unsplash.com/photo-1544716278-ca5e3f4abd8c?w=400',
        'description': 'Buku fundamental untuk mahasiswa teknik informatika',
        'sold': 0
    },
    {
        'id': 2,
        'title': 'Basis Data Teori dan Praktik',
        'author': 'Fathansyah',
        'publisher': 'Informatika Bandung',
        'isbn': '978-979-756-588-1',
        'price': 98000,
        'stock': 23,
        'category': 'Komputer',
        'condition': 'Baru',
        'rating': 4.7,
        'reviews': 89,
        'image': 'https://images.unsplash.com/photo-1555066931-4365d14bab8c?w=400',
        'description': 'Panduan lengkap database untuk mahasiswa',
        'sold': 0
    },
    {
        'id': 3,
        'title': 'Jaringan Komputer',
        'author': 'Tanenbaum',
        'publisher': 'Andi Offset',
        'isbn': '978-979-29-3678-4',
        'price': 156000,
        'stock': 8,
        'category': 'Komputer',
        'condition': 'Baru',
        'rating': 4.9,
        'reviews': 156,
        'image': 'https://images.unsplash.com/photo-1544197150-b99a580bb7a8?w=400',
        'description': 'Buku wajib untuk mata kuliah jaringan',
        'sold': 0
    },
    {
        'id': 4,
        'title': 'Matematika Diskrit',
        'author': 'Rinaldi Munir',
        'publisher': 'Informatika Bandung',
        'isbn': '978-979-756-022-9',
        'price': 87000,
        'stock': 31,
        'category': 'Matematika',
        'condition': 'Baru',
        'rating': 4.6,
        'reviews': 203,
        'image': 'https://images.unsplash.com/photo-1635070041078-e363dbe005cb?w=400',
        'description': 'Konsep dasar matematika untuk ilmu komputer',
        'sold': 0
    },
    {
        'id': 5,
        'title': 'Struktur Data dan Algoritma',
        'author': 'Wayne Snow',
        'publisher': 'Salemba Infotek',
        'isbn': '978-979-699-456-7',
        'price': 115000,
        'stock': 19,
        'category': 'Komputer',
        'condition': 'Baru',
        'rating': 4.8,
        'reviews': 167,
        'image': 'https://images.unsplash.com/photo-1516321318423-f06f85e504b3?w=400',
        'description': 'Panduan struktur data dengan Python dan C++',
        'sold': 0
    },
    {
        'id': 6,
        'title': 'Sistem Operasi',
        'author': 'Ibrahim, S.',
        'publisher': 'Andi Offset',
        'isbn': '978-979-29-4567-1',
        'price': 134000,
        'stock': 12,
        'category': 'Komputer',
        'condition': 'Baru',
        'rating': 4.7,
        'reviews': 98,
        'image': 'https://images.unsplash.com/photo-1526374965328-7f61d4dc18c5?w=400',
        'description': 'Konsep dan implementasi sistem operasi modern',
        'sold': 0
    },
    {
        'id': 7,
        'title': 'Pemrograman Web',
        'author': 'Betha Sidik',
        'publisher': 'Andi Offset',
        'isbn': '978-979-29-5678-2',
        'price': 95000,
        'stock': 27,
        'category': 'Komputer',
        'condition': 'Baru',
        'rating': 4.5,
        'reviews': 145,
        'image': 'https://images.unsplash.com/photo-1587620962725-abab7fe55159?w=400',
        'description': 'HTML, CSS, JavaScript, PHP untuk pemula',
        'sold': 0
    },
    {
        'id': 8,
        'title': 'Kecerdasan Buatan',
        'author': 'Sri Kusumadewi',
        'publisher': 'Graha Ilmu',
        'isbn': '978-979-756-789-3',
        'price': 142000,
        'stock': 14,
        'category': 'Komputer',
        'condition': 'Baru',
        'rating': 4.9,
        'reviews': 87,
        'image': 'https://images.unsplash.com/photo-1677442136019-21780ecad995?w=400',
        'description': 'AI dan Machine Learning untuk mahasiswa',
        'sold': 0
    },
    {
        'id': 9,
        'title': 'Rekayasa Perangkat Lunak',
        'author': 'Rosa A.S',
        'publisher': 'Andi Offset',
        'isbn': '978-979-29-6789-4',
        'price': 108000,
        'stock': 22,
        'category': 'Komputer',
        'condition': 'Baru',
        'rating': 4.6,
        'reviews': 112,
        'image': 'https://images.unsplash.com/photo-1551288049-bebda4e38f71?w=400',
        'description': 'Software engineering dari konsep hingga praktik',
        'sold': 0
    },
    {
        'id': 10,
        'title': 'Statistika untuk Penelitian',
        'author': 'Sugiyono',
        'publisher': 'Alfabeta',
        'isbn': '978-979-8433-45-6',
        'price': 78000,
        'stock': 35,
        'category': 'Matematika',
        'condition': 'Baru',
        'rating': 4.7,
        'reviews': 234,
        'image': 'https://images.unsplash.com/photo-1509228468518-180dd4864904?w=400',
        'description': 'Statistika deskriptif dan inferensial',
        'sold': 0
    },
    {
        'id': 11,
        'title': 'Kalkulus Edisi ke-11',
        'author': 'Varberg, Purcell, Rigdon',
        'publisher': 'Erlangga',
        'isbn': '978-979-734-567-8',
        'price': 165000,
        'stock': 9,
        'category': 'Matematika',
        'condition': 'Baru',
        'rating': 4.8,
        'reviews': 178,
        'image': 'https://images.unsplash.com/photo-1532012197267-da84d127e765?w=400',
        'description': 'Buku kalkulus komprehensif untuk teknik',
        'sold': 0
    },
    {
        'id': 12,
        'title': 'Fisika Dasar',
        'author': 'Halliday, Resnick',
        'publisher': 'Erlangga',
        'isbn': '978-979-734-890-1',
        'price': 145000,
        'stock': 16,
        'category': 'Sains',
        'condition': 'Baru',
        'rating': 4.9,
        'reviews': 201,
        'image': 'https://images.unsplash.com/photo-1636466497217-26a8cbeaf0aa?w=400',
        'description': 'Fisika mekanika, termodinamika, dan gelombang',
        'sold': 0
    },
    {
        'id': 13,
        'title': 'Manajemen Proyek TI',
        'author': 'Jogiyanto',
        'publisher': 'Andi Offset',
        'isbn': '978-979-29-7890-5',
        'price': 112000,
        'stock': 18,
        'category': 'Manajemen',
        'condition': 'Baru',
        'rating': 4.5,
        'reviews': 76,
        'image': 'https://images.unsplash.com/photo-1454165804606-c3d57bc86b40?w=400',
        'description': 'Project management untuk teknologi informasi',
        'sold': 0
    },
    {
        'id': 14,
        'title': 'Mobile Programming Android',
        'author': 'Andi Cakra',
        'publisher': 'Elex Media',
        'isbn': '978-602-0456-78-9',
        'price': 98000,
        'stock': 24,
        'category': 'Komputer',
        'condition': 'Baru',
        'rating': 4.6,
        'reviews': 134,
        'image': 'https://images.unsplash.com/photo-1512941937669-90a1b58e7e9c?w=400',
        'description': 'Panduan lengkap pemrograman Android Studio',
        'sold':0
    },
    {
        'id': 15,
        'title': 'Data Science dengan Python',
        'author': 'DataCamp Indonesia',
        'publisher': 'Elex Media',
        'isbn': '978-602-0467-89-0',
        'price': 135000,
        'stock': 20,
        'category': 'Komputer',
        'condition': 'Baru',
        'rating': 4.8,
        'reviews': 167,
        'image': 'https://images.unsplash.com/photo-1551288049-bebda4e38f71?w=400',
        'description': 'Analisis data, visualization, machine learning',
        'sold': 0
    },
    {
        'id': 16,
        'title': 'Cybersecurity Fundamentals',
        'author': 'Budi Raharjo',
        'publisher': 'Informatika Bandung',
        'isbn': '978-979-756-901-2',
        'price': 128000,
        'stock': 11,
        'category': 'Komputer',
        'condition': 'Baru',
        'rating': 4.9,
        'reviews': 92,
        'image': 'https://images.unsplash.com/photo-1550751827-4bd374c3f58b?w=400',
        'description': 'Keamanan jaringan dan sistem informasi',
        'sold': 0
    },
    {
        'id': 17,
        'title': 'Cloud Computing',
        'author': 'Romi Satria Wahono',
        'publisher': 'IlmuKomputer.Com',
        'isbn': '978-979-0456-12-3',
        'price': 118000,
        'stock': 13,
        'category': 'Komputer',
        'condition': 'Baru',
        'rating': 4.7,
        'reviews': 81,
        'image': 'https://images.unsplash.com/photo-1451187580459-43490279c0fa?w=400',
        'description': 'AWS, Google Cloud, Azure untuk enterprise',
        'sold': 0
    },
    {
        'id': 18,
        'title': 'Blockchain Technology',
        'author': 'Andreas M. Antonopoulos',
        'publisher': 'Elex Media',
        'isbn': '978-602-0478-90-1',
        'price': 145000,
        'stock': 7,
        'category': 'Komputer',
        'condition': 'Baru',
        'rating': 4.8,
        'reviews': 64,
        'image': 'https://images.unsplash.com/photo-1639762681485-074b7f938ba0?w=400',
        'description': 'Cryptocurrency dan distributed ledger',
        'sold': 0
    },
    {
        'id': 19,
        'title': 'IoT Internet of Things',
        'author': 'Oki Rahmat',
        'publisher': 'Andi Offset',
        'isbn': '978-979-29-8901-6',
        'price': 105000,
        'stock': 21,
        'category': 'Komputer',
        'condition': 'Baru',
        'rating': 4.6,
        'reviews': 98,
        'image': 'https://images.unsplash.com/photo-1558346490-a72e53ae2d4f?w=400',
        'description': 'Arduino, Raspberry Pi, sensor dan aktuator',
        'sold': 0
    },
    {
        'id': 20,
        'title': 'UI/UX Design',
        'author': 'Don Norman',
        'publisher': 'Elex Media',
        'isbn': '978-602-0489-01-2',
        'price': 125000,
        'stock': 17,
        'category': 'Desain',
        'condition': 'Baru',
        'rating': 4.9,
        'reviews': 156,
        'image': 'https://images.unsplash.com/photo-1561070791-2526d30994b5?w=400',
        'description': 'User experience dan interface design',
        'sold': 0
    }
]

# Data cart dan wishlist
carts = {}
wishlists = {}
orders = []
book_in_out_logs = []

# Shipping costs simulation
shipping_rates = {
    'JNE': {'regular': 15000, 'express': 25000},
    'J&T': {'regular': 12000, 'express': 22000},
    'SiCepat': {'regular': 13000, 'express': 23000}
}

@app.route('/')
def index():
    if 'user' in session:
        if session['role'] == 'seller':
            return redirect(url_for('seller_dashboard'))
        else:
            return redirect(url_for('buyer_dashboard'))
    return render_template('login.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        role = request.form['role']
        
        if username in users and users[username]['password'] == password and users[username]['role'] == role:
            session['user'] = username
            session['name'] = users[username]['name']
            session['role'] = role
            flash('Login berhasil!', 'success')
            if role == 'seller':
                return redirect(url_for('seller_dashboard'))
            else:
                return redirect(url_for('buyer_dashboard'))
        else:
            flash('Username, password, atau role salah!', 'error')
    
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        name = request.form['name']
        role = request.form['role']
        
        if username in users:
            flash('Username sudah terdaftar!', 'error')
        else:
            users[username] = {'password': password, 'role': role, 'name': name}
            flash('Registrasi berhasil! Silakan login.', 'success')
            return redirect(url_for('login'))
    
    return render_template('register.html')

@app.route('/logout')
def logout():
    session.clear()
    flash('Anda telah logout.', 'info')
    return redirect(url_for('login'))

# Buyer Routes
@app.route('/buyer/dashboard')
def buyer_dashboard():
    if 'user' not in session or session['role'] != 'buyer':
        return redirect(url_for('login'))
    
    # Get featured books (highest rated)
    featured_books = sorted(books, key=lambda x: x['rating'], reverse=True)[:6]
    return render_template('buyer/dashboard.html', books=featured_books)

@app.route('/buyer/catalog')
def catalog():
    if 'user' not in session or session['role'] != 'buyer':
        return redirect(url_for('login'))
    
    category = request.args.get('category', '')
    min_price = request.args.get('min_price', 0, type=int)
    max_price = request.args.get('max_price', 1000000, type=int)
    condition = request.args.get('condition', '')
    sort_by = request.args.get('sort', 'title')
    
    filtered_books = books.copy()
    
    if category:
        filtered_books = [b for b in filtered_books if b['category'] == category]
    if condition:
        filtered_books = [b for b in filtered_books if b['condition'] == condition]
    filtered_books = [b for b in filtered_books if min_price <= b['price'] <= max_price]
    
    if sort_by == 'price_asc':
        filtered_books.sort(key=lambda x: x['price'])
    elif sort_by == 'price_desc':
        filtered_books.sort(key=lambda x: x['price'], reverse=True)
    elif sort_by == 'rating':
        filtered_books.sort(key=lambda x: x['rating'], reverse=True)
    else:
        filtered_books.sort(key=lambda x: x['title'])
    
    categories = list(set(b['category'] for b in books))
    return render_template('buyer/catalog.html', books=filtered_books, categories=categories)

@app.route('/buyer/cart')
def cart():
    if 'user' not in session or session['role'] != 'buyer':
        return redirect(url_for('login'))
    
    user_cart = carts.get(session['user'], [])
    cart_items = []
    total = 0
    
    for item in user_cart:
        book = next((b for b in books if b['id'] == item['book_id']), None)
        if book:
            subtotal = book['price'] * item['quantity']
            cart_items.append({
                'book': book,
                'quantity': item['quantity'],
                'subtotal': subtotal
            })
            total += subtotal
    
    return render_template('buyer/cart.html', cart_items=cart_items, total=total)

@app.route('/buyer/add_to_cart/<int:book_id>', methods=['POST'])
def add_to_cart(book_id):
    if 'user' not in session or session['role'] != 'buyer':
        return redirect(url_for('login'))
    
    if session['user'] not in carts:
        carts[session['user']] = []
    
    quantity = int(request.form.get('quantity', 1))
    
    # Check if book already in cart
    for item in carts[session['user']]:
        if item['book_id'] == book_id:
            item['quantity'] += quantity
            flash('Jumlah buku di keranjang diperbarui!', 'success')
            return redirect(url_for('cart'))
    
    carts[session['user']].append({'book_id': book_id, 'quantity': quantity})
    flash('Buku berhasil ditambahkan ke keranjang!', 'success')
    return redirect(url_for('cart'))

@app.route('/buyer/remove_from_cart/<int:book_id>')
def remove_from_cart(book_id):
    if 'user' not in session or session['role'] != 'buyer':
        return redirect(url_for('login'))
    
    if session['user'] in carts:
        carts[session['user']] = [item for item in carts[session['user']] if item['book_id'] != book_id]
        flash('Buku dihapus dari keranjang.', 'info')
    
    return redirect(url_for('cart'))

@app.route('/buyer/wishlist')
def wishlist():
    if 'user' not in session or session['role'] != 'buyer':
        return redirect(url_for('login'))
    
    user_wishlist = wishlists.get(session['user'], [])
    wishlist_books = [b for b in books if b['id'] in user_wishlist]
    
    return render_template('buyer/wishlist.html', books=wishlist_books)

@app.route('/buyer/add_to_wishlist/<int:book_id>')
def add_to_wishlist(book_id):
    if 'user' not in session or session['role'] != 'buyer':
        return redirect(url_for('login'))
    
    if session['user'] not in wishlists:
        wishlists[session['user']] = []
    
    if book_id not in wishlists[session['user']]:
        wishlists[session['user']].append(book_id)
        flash('Buku ditambahkan ke wishlist!', 'success')
    else:
        flash('Buku sudah ada di wishlist.', 'info')
    
    return redirect(url_for('catalog'))

@app.route('/buyer/remove_from_wishlist/<int:book_id>')
def remove_from_wishlist(book_id):
    if 'user' not in session or session['role'] != 'buyer':
        return redirect(url_for('login'))
    
    if session['user'] in wishlists and book_id in wishlists[session['user']]:
        wishlists[session['user']].remove(book_id)
        flash('Buku dihapus dari wishlist.', 'info')
    
    return redirect(url_for('wishlist'))

@app.route('/buyer/checkout', methods=['GET', 'POST'])
def checkout():
    if 'user' not in session or session['role'] != 'buyer':
        return redirect(url_for('login'))
    
    user_cart = carts.get(session['user'], [])
    if not user_cart:
        flash('Keranjang belanja kosong!', 'warning')
        return redirect(url_for('cart'))
    
    cart_items = []
    total = 0
    total_weight = 0
    
    for item in user_cart:
        book = next((b for b in books if b['id'] == item['book_id']), None)
        if book:
            subtotal = book['price'] * item['quantity']
            weight = 500 * item['quantity']  # Assume 500g per book
            cart_items.append({
                'book': book,
                'quantity': item['quantity'],
                'subtotal': subtotal
            })
            total += subtotal
            total_weight += weight
    
    if request.method == 'POST':
        courier = request.form.get('courier')
        service = request.form.get('service')
        address = request.form.get('address')
        
        shipping_cost = shipping_rates[courier][service]
        grand_total = total + shipping_cost
        
        # Create order
        order = {
            'id': len(orders) + 1,
            'buyer': session['user'],
            'buyer_name': session['name'],
            'items': cart_items,
            'subtotal': total,
            'courier': courier,
            'service': service,
            'shipping_cost': shipping_cost,
            'total': grand_total,
            'address': address,
            'status': 'Menunggu Pembayaran',
            'date': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'resi': ''
        }
        orders.append(order)
        
        # Update book stock and sold count
        for item in cart_items:
            book = next((b for b in books if b['id'] == item['book']['id']), None)
            if book:
                book['stock'] -= item['quantity']
                book['sold'] += item['quantity']
                
                # Log book out
                book_in_out_logs.append({
                    'book_id': book['id'],
                    'book_title': book['title'],
                    'type': 'out',
                    'quantity': item['quantity'],
                    'date': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                    'order_id': order['id']
                })
        
        # Clear cart
        carts[session['user']] = []
        
        flash('Pesanan berhasil dibuat! Silakan lakukan pembayaran.', 'success')
        return render_template('buyer/checkout.html', 
                             order=order, 
                             cart_items=cart_items, 
                             total=total, 
                             shipping_cost=shipping_cost,
                             grand_total=grand_total,
                             show_qris=True)
    
    return render_template('buyer/checkout.html', 
                         cart_items=cart_items, 
                         total=total,
                         shipping_rates=shipping_rates)

@app.route('/buyer/book/<int:book_id>')
def book_detail(book_id):
    if 'user' not in session or session['role'] != 'buyer':
        return redirect(url_for('login'))
    
    book = next((b for b in books if b['id'] == book_id), None)
    if not book:
        flash('Buku tidak ditemukan!', 'error')
        return redirect(url_for('catalog'))
    
    # Related books (same category)
    related_books = [b for b in books if b['category'] == book['category'] and b['id'] != book_id][:4]
    
    return render_template('buyer/book_detail.html', book=book, related_books=related_books)

# Seller Routes
@app.route('/seller/dashboard')
def seller_dashboard():
    if 'user' not in session or session['role'] != 'seller':
        return redirect(url_for('login'))
    
    # Statistics
    total_books = len(books)
    total_stock = sum(b['stock'] for b in books)
    total_sold = sum(b['sold'] for b in books)
    total_revenue = sum(b['sold'] * b['price'] for b in books)
    
    # Recent orders
    recent_orders = [o for o in orders if o['status'] != 'Selesai'][-5:]
    
    # Top selling books
    top_books = sorted(books, key=lambda x: x['sold'], reverse=True)[:5]
    
    return render_template('seller/dashboard.html', 
                         total_books=total_books,
                         total_stock=total_stock,
                         total_sold=total_sold,
                         total_revenue=total_revenue,
                         recent_orders=recent_orders,
                         top_books=top_books)

@app.route('/seller/manage-books')
def manage_books():
    if 'user' not in session or session['role'] != 'seller':
        return redirect(url_for('login'))
    
    return render_template('seller/manage-books.html', books=books)

@app.route('/seller/add-book', methods=['GET', 'POST'])
def add_book():
    if 'user' not in session or session['role'] != 'seller':
        return redirect(url_for('login'))
    
    if request.method == 'POST':
        new_id = max(b['id'] for b in books) + 1 if books else 1
        
        new_book = {
            'id': new_id,
            'title': request.form['title'],
            'author': request.form['author'],
            'publisher': request.form['publisher'],
            'isbn': request.form['isbn'],
            'price': int(request.form['price']),
            'stock': int(request.form['stock']),
            'category': request.form['category'],
            'condition': request.form['condition'],
            'rating': 0,
            'reviews': 0,
            'image': request.form.get('image', 'https://images.unsplash.com/photo-1544716278-ca5e3f4abd8c?w=400'),
            'description': request.form['description'],
            'sold': 0
        }
        
        books.append(new_book)
        
        # Log book in
        book_in_out_logs.append({
            'book_id': new_id,
            'book_title': new_book['title'],
            'type': 'in',
            'quantity': new_book['stock'],
            'date': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'order_id': None
        })
        
        flash('Buku berhasil ditambahkan!', 'success')
        return redirect(url_for('manage_books'))
    
    return render_template('seller/add-book.html')

@app.route('/seller/edit-book/<int:book_id>', methods=['GET', 'POST'])
def edit_book(book_id):
    if 'user' not in session or session['role'] != 'seller':
        return redirect(url_for('login'))
    
    book = next((b for b in books if b['id'] == book_id), None)
    if not book:
        flash('Buku tidak ditemukan!', 'error')
        return redirect(url_for('manage_books'))
    
    if request.method == 'POST':
        old_stock = book['stock']
        
        book['title'] = request.form['title']
        book['author'] = request.form['author']
        book['publisher'] = request.form['publisher']
        book['isbn'] = request.form['isbn']
        book['price'] = int(request.form['price'])
        book['stock'] = int(request.form['stock'])
        book['category'] = request.form['category']
        book['condition'] = request.form['condition']
        book['description'] = request.form['description']
        
        # Log stock change
        if book['stock'] > old_stock:
            book_in_out_logs.append({
                'book_id': book_id,
                'book_title': book['title'],
                'type': 'in',
                'quantity': book['stock'] - old_stock,
                'date': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                'order_id': None
            })
        elif book['stock'] < old_stock:
            book_in_out_logs.append({
                'book_id': book_id,
                'book_title': book['title'],
                'type': 'out',
                'quantity': old_stock - book['stock'],
                'date': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                'order_id': None,
                'note': 'Penyesuaian stok manual'
            })
        
        flash('Buku berhasil diupdate!', 'success')
        return redirect(url_for('manage_books'))
    
    return render_template('seller/edit-book.html', book=book)

@app.route('/seller/delete-book/<int:book_id>')
def delete_book(book_id):
    if 'user' not in session or session['role'] != 'seller':
        return redirect(url_for('login'))
    
    global books
    books = [b for b in books if b['id'] != book_id]
    flash('Buku berhasil dihapus!', 'success')
    return redirect(url_for('manage_books'))

@app.route('/seller/orders')
def seller_orders():
    if 'user' not in session or session['role'] != 'seller':
        return redirect(url_for('login'))
    
    return render_template('seller/orders.html', orders=orders)

@app.route('/seller/update-order-status/<int:order_id>', methods=['POST'])
def update_order_status(order_id):
    if 'user' not in session or session['role'] != 'seller':
        return redirect(url_for('login'))
    
    order = next((o for o in orders if o['id'] == order_id), None)
    if order:
        order['status'] = request.form['status']
        order['resi'] = request.form.get('resi', '')
        flash('Status pesanan diupdate!', 'success')
    
    return redirect(url_for('seller_orders'))

@app.route('/seller/stock')
def stock_management():
    if 'user' not in session or session['role'] != 'seller':
        return redirect(url_for('login'))
    
    # Book in/out logs
    logs = sorted(book_in_out_logs, key=lambda x: x['date'], reverse=True)
    
    return render_template('seller/stock.html', logs=logs, books=books)

    
    # Calculate statistics
    total_revenue = sum(b['sold'] * b['price'] for b in books)
    total_sold = sum(b['sold'] for b in books)
    
    # Revenue by category
    category_revenue = {}
    for book in books:
        revenue = book['sold'] * book['price']
        if book['category'] in category_revenue:
            category_revenue[book['category']] += revenue
        else:
            category_revenue[book['category']] = revenue
    
    # Monthly sales (simulated)
    months = ['Jan', 'Feb', 'Mar', 'Apr', 'Mei', 'Jun', 'Jul', 'Agu', 'Sep', 'Okt', 'Nov', 'Des']
    monthly_sales = [total_sold // 12 + i*5 for i in range(12)]  # Simulated data
    
    return render_template('seller/stats.html', 
                         total_revenue=total_revenue,
                         total_sold=total_sold,
                         category_revenue=category_revenue,
                         months=months,
                         monthly_sales=monthly_sales,
                         books=books)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)