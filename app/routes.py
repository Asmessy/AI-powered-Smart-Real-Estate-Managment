from flask import (Blueprint, render_template, request,
                   redirect, url_for, session, flash, current_app, jsonify)
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
import os
from .db import get_db, log_activity

main_bp = Blueprint('main', __name__)


# ── Helpers ──────────────────────────────────────────────────────────────────
def login_required(f):
    from functools import wraps
    @wraps(f)
    def decorated(*args, **kwargs):
        if 'user_id' not in session:
            flash('Please login to continue.', 'warning')
            return redirect(url_for('main.login'))
        return f(*args, **kwargs)
    return decorated

def admin_required(f):
    from functools import wraps
    @wraps(f)
    def decorated(*args, **kwargs):
        if session.get('user_role') != 'admin':
            flash('Access denied. Admins only.', 'danger')
            return redirect(url_for('main.login'))
        return f(*args, **kwargs)
    return decorated


# ── Public pages ─────────────────────────────────────────────────────────────
@main_bp.route('/')
def home():
    db = get_db()
    properties = db.execute(
        "SELECT * FROM properties WHERE status IN ('active', 'booked') ORDER BY created_at DESC LIMIT 6"
    ).fetchall()
    
    wishlist_ids = []
    if 'user_id' in session:
        rows = db.execute("SELECT property_id FROM wishlist WHERE user_id = ?", (session['user_id'],)).fetchall()
        wishlist_ids = [row['property_id'] for row in rows]
        
    return render_template('home.html', properties=properties, wishlist_ids=wishlist_ids)


@main_bp.route('/properties')
def properties():
    db = get_db()
    location = request.args.get('location')
    prop_type = request.args.get('type')
    budget   = request.args.get('budget')

    query = "SELECT * FROM properties WHERE status IN ('active', 'booked')"
    params = []

    if location:
        query += " AND location LIKE ?"
        params.append(f"%{location}%")
    
    if prop_type:
        if prop_type == 'Apartment': prop_type = 'Flat'
        query += " AND (title LIKE ? OR feature LIKE ? OR image_url LIKE ?)"
        params.extend([f"%{prop_type}%", f"%{prop_type}%", f"%{prop_type}%"])

    query += " ORDER BY created_at DESC"
    
    props = db.execute(query, params).fetchall()
    
    wishlist_ids = []
    if 'user_id' in session:
        rows = db.execute("SELECT property_id FROM wishlist WHERE user_id = ?", (session['user_id'],)).fetchall()
        wishlist_ids = [row['property_id'] for row in rows]
        
    return render_template('properties.html', properties=props, wishlist_ids=wishlist_ids)


@main_bp.route('/about')
def about():
    return render_template('about.html')


@main_bp.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name    = request.form.get('name', '').strip()
        email   = request.form.get('email', '').strip().lower()
        subject = request.form.get('subject', '').strip()
        message = request.form.get('message', '').strip()

        if not all([name, email, subject, message]):
            return {"status": "error", "message": "Please fill all blanks."}

        db = get_db()
        db.execute(
            "INSERT INTO enquiries (name, email, subject, message) VALUES (?,?,?,?)",
            (name, email, subject, message)
        )
        db.commit()
        
        user_name = session.get('user_name', 'Guest')
        user_email = session.get('user_email', email)
        log_activity(db, user_name, user_email, f"Sent enquiry: {subject}")

        return {"status": "success", "message": "Our Team will be in touch soon"}

    return render_template('contact.html')


@main_bp.route('/wishlist/toggle/<int:property_id>', methods=['POST'])
@login_required
def toggle_wishlist(property_id):
    db = get_db()
    user_id = session['user_id']
    
    existing = db.execute(
        "SELECT id FROM wishlist WHERE user_id = ? AND property_id = ?",
        (user_id, property_id)
    ).fetchone()
    
    if existing:
        db.execute(
            "DELETE FROM wishlist WHERE user_id = ? AND property_id = ?",
            (user_id, property_id)
        )
        db.commit()
        return {"status": "success", "action": "removed"}
    else:
        db.execute(
            "INSERT INTO wishlist (user_id, property_id) VALUES (?, ?)",
            (user_id, property_id)
        )
        db.commit()
        return {"status": "success", "action": "added"}


@main_bp.route('/property/book/<int:property_id>', methods=['POST'])
@login_required
def book_property(property_id):
    db = get_db()
    user_id = session['user_id']
    
    prop = db.execute("SELECT title, status FROM properties WHERE id = ?", (property_id,)).fetchone()
    if not prop or prop['status'] != 'active':
        return {"status": "error", "message": "Property is not available for booking."}
    
    db.execute(
        "INSERT INTO bookings (user_id, property_id) VALUES (?, ?)",
        (user_id, property_id)
    )
    
    db.execute("UPDATE properties SET status = 'booked' WHERE id = ?", (property_id,))
    db.commit()
    
    log_activity(db, session['user_name'], session['user_email'], f"Booked property: {prop['title']}")
    
    return {
        "status": "success", 
        "message": "Thank you for interested in the property will get in touch soon"
    }


# ── Signup ────────────────────────────────────────────────────────────────────
@main_bp.route('/auth/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        name     = request.form.get('name', '').strip()
        email    = request.form.get('email', '').strip().lower()
        password = request.form.get('password', '')

        if not name or not email or not password:
            flash('All fields are required.', 'danger')
            return render_template('auth/signup.html')
        if len(password) < 6:
            flash('Password must be at least 6 characters.', 'danger')
            return render_template('auth/signup.html')

        db = get_db()
        if db.execute("SELECT id FROM users WHERE email=?", (email,)).fetchone():
            flash('An account with that email already exists.', 'warning')
            return render_template('auth/signup.html')

        db.execute(
            "INSERT INTO users (name, email, password, role) VALUES (?,?,?,?)",
            (name, email, generate_password_hash(password), 'customer')
        )
        db.commit()
        log_activity(db, name, email, 'Signed up')

        flash('Account created! Please login.', 'success')
        return redirect(url_for('main.login'))

    return render_template('auth/signup.html')


# ── Login ─────────────────────────────────────────────────────────────────────
@main_bp.route('/auth/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email    = request.form.get('email', '').strip().lower()
        password = request.form.get('password', '')

        if not email or not password:
            flash('Please fill in all fields.', 'danger')
            return render_template('auth/login.html')

        db   = get_db()
        user = db.execute("SELECT * FROM users WHERE email=?", (email,)).fetchone()

        if not user or not check_password_hash(user['password'], password):
            flash('Invalid email or password.', 'danger')
            return render_template('auth/login.html')

        session.clear()
        session['user_id']    = user['id']
        session['user_name']  = user['name']
        session['user_email'] = user['email']
        session['user_role']  = user['role']

        log_activity(db, user['name'], user['email'], 'Logged in')
        flash(f"Welcome back, {user['name']}!", 'success')

        return redirect(
            url_for('main.admin_dashboard') if user['role'] == 'admin'
            else url_for('main.customer_dashboard')
        )

    return render_template('auth/login.html')


# ── Logout ────────────────────────────────────────────────────────────────────
@main_bp.route('/auth/logout')
def logout():
    session.clear()
    flash('You have been logged out.', 'info')
    return redirect(url_for('main.home'))


# ── Customer Dashboard ────────────────────────────────────────────────────────
@main_bp.route('/customer/dashboard')
@login_required
def customer_dashboard():
    db = get_db()
    user_id = session['user_id']

    # Fetch wishlist properties
    wishlist_props = db.execute("""
        SELECT p.* FROM properties p
        JOIN wishlist w ON p.id = w.property_id
        WHERE w.user_id = ?
    """, (user_id,)).fetchall()
    
    # Fetch booked properties
    booked_props = db.execute("""
        SELECT p.*, b.created_at as booking_date FROM properties p
        JOIN bookings b ON p.id = b.property_id
        WHERE b.user_id = ?
    """, (user_id,)).fetchall()
    
    # Fetch user's own submitted listings
    my_listings = db.execute(
        "SELECT * FROM user_listings WHERE user_id = ? ORDER BY created_at DESC",
        (user_id,)
    ).fetchall()
    
    # Simple recommendation or recent properties
    recent_properties = db.execute(
        "SELECT * FROM properties WHERE status='active' ORDER BY created_at DESC LIMIT 4"
    ).fetchall()
    
    stats = {
        'saved_properties': len(wishlist_props),
        'site_visits': len(booked_props),
        'my_listings': len(my_listings),
        'alerts': 0
    }
    
    return render_template('customer/dashboard.html',
                           user_name=session.get('user_name'),
                           user_email=session.get('user_email'),
                           wishlist=wishlist_props,
                           booked=booked_props,
                           properties=recent_properties,
                           my_listings=my_listings,
                           stats=stats)


# ── User: Submit Property Listing ─────────────────────────────────────────────
@main_bp.route('/user/listing/submit', methods=['POST'])
@login_required
def user_submit_listing():
    title     = request.form.get('title', '').strip()
    location  = request.form.get('location', '').strip()
    price     = request.form.get('price', '').strip()
    land_size = request.form.get('land_size', '').strip()
    bedrooms  = request.form.get('bedrooms', 1)
    has_pool    = 1 if request.form.get('has_pool') else 0
    has_garden  = 1 if request.form.get('has_garden') else 0
    has_balcony = 1 if request.form.get('has_balcony') else 0

    if not all([title, location, price, land_size]):
        flash('Please fill all required fields.', 'danger')
        return redirect(url_for('main.customer_dashboard'))

    image_file = request.files.get('image')
    image_url = 'images/villa1.jpg'
    if image_file and image_file.filename:
        filename = secure_filename(image_file.filename)
        save_dir = os.path.join(current_app.root_path, 'static', 'images')
        os.makedirs(save_dir, exist_ok=True)
        image_file.save(os.path.join(save_dir, filename))
        image_url = f'images/{filename}'

    db = get_db()
    db.execute(
        """INSERT INTO user_listings 
           (user_id, user_name, user_email, title, location, price, land_size,
            bedrooms, has_pool, has_garden, has_balcony, image_url, status)
           VALUES (?,?,?,?,?,?,?,?,?,?,?,?,'pending')""",
        (session['user_id'], session['user_name'], session['user_email'],
         title, location, price, land_size, int(bedrooms),
         has_pool, has_garden, has_balcony, image_url)
    )
    db.commit()
    log_activity(db, session['user_name'], session['user_email'],
                 f'Submitted property listing: {title}')

    flash(f'Your property "{title}" has been submitted for admin review!', 'success')
    return redirect(url_for('main.customer_dashboard'))


# ═══════════════════════════════════════════════════════════════════════════════
#  ADMIN ROUTES
# ═══════════════════════════════════════════════════════════════════════════════

@main_bp.route('/admin/dashboard')
@admin_required
def admin_dashboard():
    db = get_db()

    total_users      = db.execute("SELECT COUNT(*) AS total FROM users WHERE role='customer'").fetchone()['total']
    total_properties = db.execute("SELECT COUNT(*) AS total FROM properties").fetchone()['total']
    active_props     = db.execute("SELECT COUNT(*) AS total FROM properties WHERE status='active'").fetchone()['total']
    recent_users     = db.execute(
        "SELECT name, email, created_at FROM users WHERE role='customer' ORDER BY created_at DESC LIMIT 10"
    ).fetchall()
    all_properties   = db.execute(
        "SELECT * FROM properties ORDER BY created_at DESC"
    ).fetchall()
    activity         = db.execute(
        "SELECT * FROM activity_log ORDER BY created_at DESC LIMIT 15"
    ).fetchall()
    
    bookings         = db.execute("""
        SELECT b.*, u.name as user_name, u.email as user_email, p.title as property_title 
        FROM bookings b
        JOIN users u ON b.user_id = u.id
        JOIN properties p ON b.property_id = p.id
        ORDER BY b.created_at DESC
    """).fetchall()

    # Calculate booking stats for graph (last 7 days)
    if current_app.config.get('DB_TYPE') == 'mysql':
        stats_query = """
            SELECT DATE(created_at) as date, COUNT(*) as count 
            FROM bookings 
            WHERE created_at >= DATE_SUB(CURDATE(), INTERVAL 7 DAY)
            GROUP BY DATE(created_at)
            ORDER BY date ASC
        """
    else:
        stats_query = """
            SELECT date(created_at) as date, COUNT(*) as count 
            FROM bookings 
            WHERE created_at >= date('now', '-7 days')
            GROUP BY date(created_at)
            ORDER BY date ASC
        """
    booking_stats = db.execute(stats_query).fetchall()
    
    chart_labels = [str(row['date']) for row in booking_stats]
    chart_data = [row['count'] for row in booking_stats]

    enquiries = db.execute(
        "SELECT * FROM enquiries ORDER BY created_at DESC"
    ).fetchall()

    # User-submitted listings (pending and all)
    user_listings = db.execute(
        "SELECT * FROM user_listings ORDER BY created_at DESC"
    ).fetchall()
    pending_listings_count = db.execute(
        "SELECT COUNT(*) AS cnt FROM user_listings WHERE status='pending'"
    ).fetchone()['cnt']

    return render_template('admin/dashboard.html',
                           total_users=total_users,
                           total_properties=total_properties,
                           active_props=active_props,
                           recent_users=recent_users,
                           all_properties=all_properties,
                           activity=activity,
                           bookings=bookings,
                           enquiries=enquiries,
                           chart_labels=chart_labels,
                           chart_data=chart_data,
                           user_listings=user_listings,
                           pending_listings_count=pending_listings_count)


# ── Admin: Review / Accept / Reject User Listing ──────────────────────────────
@main_bp.route('/admin/listing/review/<int:listing_id>', methods=['POST'])
@admin_required
def admin_review_listing(listing_id):
    action     = request.form.get('action')          # 'approve' or 'reject'
    admin_note = request.form.get('admin_note', '').strip()

    # Editable fields (admin can update before approving)
    title     = request.form.get('title', '').strip()
    location  = request.form.get('location', '').strip()
    price     = request.form.get('price', '').strip()
    land_size = request.form.get('land_size', '').strip()
    bedrooms  = request.form.get('bedrooms', 1)
    has_pool    = 1 if request.form.get('has_pool') else 0
    has_garden  = 1 if request.form.get('has_garden') else 0
    has_balcony = 1 if request.form.get('has_balcony') else 0

    db = get_db()
    listing = db.execute("SELECT * FROM user_listings WHERE id=?", (listing_id,)).fetchone()
    if not listing:
        flash('Listing not found.', 'danger')
        return redirect(url_for('main.admin_dashboard') + '#user_listings')

    # Handle new image upload
    image_url = listing['image_url']
    image_file = request.files.get('image')
    if image_file and image_file.filename:
        filename = secure_filename(image_file.filename)
        save_dir = os.path.join(current_app.root_path, 'static', 'images')
        os.makedirs(save_dir, exist_ok=True)
        image_file.save(os.path.join(save_dir, filename))
        image_url = f'images/{filename}'

    if action == 'approve':
        # Build feature string from amenities
        amenities = []
        if has_pool:    amenities.append('Pool')
        if has_garden:  amenities.append('Garden')
        if has_balcony: amenities.append('Balcony')
        feature = ', '.join(amenities) if amenities else 'Standard'

        # Insert into live properties table
        db.execute(
            """INSERT INTO properties
               (title, location, price, land_size, bedrooms, feature, image_url, status)
               VALUES (?,?,?,?,?,?,?,'active')""",
            (title or listing['title'],
             location or listing['location'],
             price or listing['price'],
             land_size or listing['land_size'],
             int(bedrooms),
             feature, image_url)
        )
        db.commit()

        # Get the new property id
        new_prop = db.execute("SELECT id FROM properties ORDER BY id DESC LIMIT 1").fetchone()
        new_prop_id = new_prop['id'] if new_prop else None

        # Update user_listing status → approved
        db.execute(
            """UPDATE user_listings
               SET status='approved', admin_note=?, property_id=?,
                   title=?, location=?, price=?, land_size=?, bedrooms=?,
                   has_pool=?, has_garden=?, has_balcony=?, image_url=?
               WHERE id=?""",
            (admin_note, new_prop_id,
             title or listing['title'],
             location or listing['location'],
             price or listing['price'],
             land_size or listing['land_size'],
             int(bedrooms), has_pool, has_garden, has_balcony,
             image_url, listing_id)
        )
        db.commit()

        log_activity(db, session['user_name'], session['user_email'],
                     f"Approved user listing: {listing['title']} by {listing['user_email']}")
        flash(f'Listing "{listing["title"]}" approved and published!', 'success')

    elif action == 'reject':
        reject_note = admin_note if admin_note else 'Your property is denied.'
        db.execute(
            """UPDATE user_listings
               SET status='rejected', admin_note=?
               WHERE id=?""",
            (reject_note, listing_id)
        )
        db.commit()

        log_activity(db, session['user_name'], session['user_email'],
                     f"Rejected user listing: {listing['title']} by {listing['user_email']}")
        flash(f'Listing "{listing["title"]}" has been rejected.', 'warning')

    else:
        # action field was empty — should not happen with the JS fix, but guard anyway
        flash(f'Invalid action "{action}". Please try again.', 'danger')

    return redirect(url_for('main.admin_dashboard') + '#user_listings')


# ── Admin: Get listing details as JSON (for review modal) ────────────────────
@main_bp.route('/admin/listing/details/<int:listing_id>', methods=['GET'])
@admin_required
def admin_listing_details(listing_id):
    db = get_db()
    listing = db.execute("SELECT * FROM user_listings WHERE id=?", (listing_id,)).fetchone()
    if not listing:
        return jsonify({'error': 'Not found'}), 404
    return jsonify(dict(listing))


# ── Admin: Add Property ──────────────────────────────────────────────────────
@main_bp.route('/admin/property/add', methods=['POST'])
@admin_required
def admin_add_property():
    title     = request.form.get('title', '').strip()
    location  = request.form.get('location', '').strip()
    price     = request.form.get('price', '').strip()
    land_size = request.form.get('land_size', '').strip()
    bedrooms  = request.form.get('bedrooms', 1)
    feature   = request.form.get('feature', '').strip()
    status    = request.form.get('status', 'active')

    image_file = request.files.get('image')
    image_url = 'images/villa1.jpg'
    if image_file and image_file.filename:
        filename = secure_filename(image_file.filename)
        save_dir = os.path.join(current_app.root_path, 'static', 'images')
        os.makedirs(save_dir, exist_ok=True)
        image_file.save(os.path.join(save_dir, filename))
        image_url = f'images/{filename}'

    if not all([title, location, price, land_size, feature]):
        flash('All property fields are required.', 'danger')
        return redirect(url_for('main.admin_dashboard'))

    db = get_db()
    db.execute(
        """INSERT INTO properties
           (title, location, price, land_size, bedrooms, feature, image_url, status)
           VALUES (?,?,?,?,?,?,?,?)""",
        (title, location, price, land_size, int(bedrooms), feature, image_url, status)
    )
    db.commit()
    log_activity(db, session['user_name'], session['user_email'],
                 f'Added property: {title}')

    flash(f'Property "{title}" added successfully!', 'success')
    return redirect(url_for('main.admin_dashboard'))


@main_bp.route('/admin/property/edit/<int:property_id>', methods=['POST'])
@admin_required
def admin_edit_property(property_id):
    title     = request.form.get('title', '').strip()
    location  = request.form.get('location', '').strip()
    price     = request.form.get('price', '').strip()
    land_size = request.form.get('land_size', '').strip()
    bedrooms  = request.form.get('bedrooms', 1)
    feature   = request.form.get('feature', '').strip()
    status    = request.form.get('status', 'active')

    db = get_db()
    property_data = db.execute("SELECT image_url FROM properties WHERE id=?", (property_id,)).fetchone()
    image_url = property_data['image_url'] if property_data else 'images/villa1.jpg'

    image_file = request.files.get('image')
    if image_file and image_file.filename:
        filename = secure_filename(image_file.filename)
        save_dir = os.path.join(current_app.root_path, 'static', 'images')
        os.makedirs(save_dir, exist_ok=True)
        image_file.save(os.path.join(save_dir, filename))
        image_url = f'images/{filename}'

    if not all([title, location, price, land_size, feature]):
        flash('All property fields are required.', 'danger')
        return redirect(url_for('main.admin_dashboard'))

    db.execute(
        """UPDATE properties 
           SET title=?, location=?, price=?, land_size=?, bedrooms=?, feature=?, image_url=?, status=?
           WHERE id=?""",
        (title, location, price, land_size, int(bedrooms), feature, image_url, status, property_id)
    )
    db.commit()
    log_activity(db, session['user_name'], session['user_email'],
                 f'Updated property: {title}')

    flash(f'Property "{title}" updated successfully!', 'success')
    return redirect(url_for('main.admin_dashboard'))


@main_bp.route('/admin/property/delete/<int:property_id>', methods=['POST'])
@admin_required
def admin_delete_property(property_id):
    db  = get_db()
    row = db.execute("SELECT title FROM properties WHERE id=?", (property_id,)).fetchone()
    if row:
        db.execute("DELETE FROM properties WHERE id=?", (property_id,))
        db.commit()
        log_activity(db, session['user_name'], session['user_email'],
                     f'Deleted property: {row["title"]}')
        flash(f'Property "{row["title"]}" deleted.', 'info')
    return redirect(url_for('main.admin_dashboard'))


@main_bp.route('/admin/property/toggle/<int:property_id>', methods=['POST'])
@admin_required
def admin_toggle_property(property_id):
    db  = get_db()
    row = db.execute("SELECT title, status FROM properties WHERE id=?", (property_id,)).fetchone()
    if row:
        new_status = 'active' if row['status'] != 'active' else 'pending'
        db.execute("UPDATE properties SET status=? WHERE id=?", (new_status, property_id))
        db.commit()
        flash(f'"{row["title"]}" is now {new_status}.', 'info')
    return redirect(url_for('main.admin_dashboard'))
