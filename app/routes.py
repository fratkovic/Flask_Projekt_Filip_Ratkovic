from flask import render_template, flash, redirect, url_for, request
from werkzeug.utils import secure_filename
import os
from app.forms import LoginForm, ReservationForm, EditTrainingForm
from flask import Blueprint

bp = Blueprint('main', __name__)

reservations = []

training_items = [
    {"id": 1, "name": "HIIT Trening (45 min)",
     "description": "Visoko intenzivni intervalni trening za maksimalno sagorijevanje kalorija.", "price": 8,
     "image_url": "/static/images/hiit.jpg"},
    {"id": 2, "name": "Joga & Istezanje", "description": "Relaksirajući sat fokusiran na fleksibilnost, ravnotežu i disanje.",
     "price": 10, "image_url": "/static/images/joga.jpeg"},
    {"id": 3, "name": "Grupni spinning",
     "description": "Vođeni biciklistički trening uz motivirajuću glazbu i trenera.", "price": 12,
     "image_url": "/static/images/spinning.jpg"},
    {"id": 4, "name": "Osobni Trener (1h)", "description": "Individualni trening prilagođen vašim ciljevima i potrebama.",
     "price": 25, "image_url": "/static/images/osobni_trener.jpg"},
    {"id": 5, "name": "Pilates Mat", "description": "Trening snage i kontrole, fokusiran na jačanje 'core' mišića.",
     "price": 10, "image_url": "/static/images/pilates.jpg"},
    {"id": 6, "name": "Cardio Kickboxing",
     "description": "Zabavan i intenzivan trening inspiriran borilačkim vještinama.",
     "price": 9, "image_url": "/static/images/kickboxing.jpg"},
]


@bp.route('/')
@bp.route('/index')
def index():
    specials = [
        {"name": "Mjesec dana neograničeno", "description": "Neograničen pristup svim grupnim treninzima na 30 dana.", "price": 50,
         "image_url": "/static/images/promo_1.jpg"},
        {"name": "Uvodni Paket (3 Treninga)", "description": "Upoznajte naše trenere kroz 3 probna treninga po sniženoj cijeni.",
         "price": 25, "image_url": "/static/images/promo_2.jpg"},
        {"name": "Paket za parove", "description": "Popust na mjesečnu članarinu za dvoje.",
         "price": 80, "image_url": "/static/images/promo_3.jpg"},
        {"name": "Vikend jutarnja joga", "description": "Poseban termin Yoge subotom ujutro s doručkom.", "price": 15,
         "image_url": "/static/images/promo_4.jpg"},
    ]
    return render_template('home.html', specials=specials)


@bp.route('/about')
def about():
    return render_template('about.html')


@bp.route('/schedule') 
def schedule(): 
    return render_template('schedule.html', training_items=training_items) 


@bp.route('/packages') 
def packages():
    specials = [
        {"name": "Mjesec dana neograničeno", "description": "Neograničen pristup svim grupnim treninzima na 30 dana.", "price": 50,
         "image_url": "/static/images/promo_1.jpg"},
        {"name": "Uvodni Paket (3 Treninga)", "description": "Upoznajte naše trenere kroz 3 probna treninga po sniženoj cijeni.",
         "price": 25, "image_url": "/static/images/promo_2.jpg"},
        {"name": "Paket za parove", "description": "Popust na mjesečnu članarinu za dvoje.",
         "price": 80, "image_url": "/static/images/promo_3.jpg"},
        {"name": "Vikend jutarnja joga", "description": "Poseban termin Yoge subotom ujutro s doručkom.", "price": 15,
         "image_url": "/static/images/promo_4.jpg"},
    ]
    return render_template('packages.html', specials=specials) 


@bp.route('/reservation', methods=['GET', 'POST'])
def reservation():
    form = ReservationForm()
    if form.validate_on_submit():
        reservation_data = {
            "name": form.name.data,
            "email": form.email.data,
            "date": form.date.data.strftime('%Y-%m-%d'),
            "time": form.time.data.strftime('%H:%M'),
            "guests": form.guests.data 
        }
        reservations.append(reservation_data)
        flash('Vaša rezervacija termina je uspješno zabilježena! Vidimo se na treningu!') 
        return redirect(url_for('main.index'))
    return render_template('reservation.html', form=form)


@bp.route('/reservations')
def list_reservations():
    return render_template('reservations.html', reservations=reservations)


@bp.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        flash('Uspješno ste se prijavili.')
        return redirect(url_for('main.index'))
    return render_template('login.html', form=form)


@bp.route('/logout')
def logout():
    flash('Uspješno ste se odjavili.')
    return redirect(url_for('main.index'))


@bp.route('/admin')
def admin():
    return render_template('admin/dashboard.html', training_items=training_items) 


@bp.route('/admin/edit_training/<int:id>', methods=['GET', 'POST'])  
def edit_training_item(id): 
    form = EditTrainingForm()
    training_item = next((item for item in training_items if item["id"] == id), None) 
    if not training_item:
        flash('Training item not found.')
        return redirect(url_for('main.admin'))

    if form.validate_on_submit():
        training_item["name"] = form.name.data
        training_item["description"] = form.description.data
        training_item["price"] = form.price.data
        if form.image.data:
            image_file = form.image.data
            filename = secure_filename(image_file.filename)
            image_path = os.path.join('app/static/images', filename)
            image_file.save(image_path)
            training_item["image_url"] = f"/static/images/{filename}"
        flash('Training item has been updated.') 
        return redirect(url_for('main.admin'))
    elif request.method == 'GET':
        form.name.data = training_item["name"]
        form.description.data = training_item["description"]
        form.price.data = training_item["price"]
    return render_template('admin/edit_training.html', form=form, item=training_item) 


@bp.route('/admin/add_training', methods=['GET', 'POST']) 
def add_training_item(): 
    form = EditTrainingForm()
    if form.validate_on_submit():
        try:
            new_id = max(item['id'] for item in training_items) + 1 if training_items else 1 
            new_item = {
                "id": new_id,
                "name": form.name.data,
                "description": form.description.data,
                "price": form.price.data,
            }
            if form.image.data:
                image_file = form.image.data
                filename = secure_filename(image_file.filename)
                image_path = os.path.join('app/static/images', filename)
                image_file.save(image_path)
                new_item["image_url"] = f"/static/images/{filename}"
            else:
                new_item["image_url"] = "/static/images/default.jpg" 
            training_items.append(new_item) 
            flash('New training item has been added.') 
            return redirect(url_for('main.admin'))
        except Exception as e:
            print(f"Error occurred: {e}")
            flash('An error occurred while adding the training item.')
    return render_template('admin/edit_training.html', form=form) 