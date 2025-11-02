from flask import (
  Blueprint,
  render_template,
  url_for,
  redirect,
  request,
  flash,
  g
  )

from werkzeug.exceptions import abort

from flaskr.routes.auth.auth import login_required
from flaskr.db import get_db

bp_add_item = Blueprint("add_item", __name__)


# @bp_add_item.route("/manage_item")
# @login_required
# def manage_item():
#     db = get_db()
#     # Fetch categories and subcategories to populate a dropdown menu in the form
#     data = db.execute(
#         "SELECT p.id as id, p.name as product, p.description as description, p.barcode as barcode, c.name as category, s.name as subcategory FROM product p JOIN subcategory s ON p.subcategory_id = s.id JOIN category c ON s.category_id = c.id ORDER BY c.name, s.name"
#     ).fetchall()
#     return render_template("management/add_item.html", data=data)

@bp_add_item.route("/add_item", methods=("GET", "POST"))
@login_required
def add_item():
    if request.method == "POST":
        # Get data from the form
        name = request.form["name"].strip()
        description = request.form["description"].strip()
        barcode = request.form["barcode"].strip()
        subcategory_name = request.form["subcategory"].strip()

        subcategory_id = None

        db = get_db()
        error = None

        # Basic form validation
        if not name:
            error = "Product name is required."
        elif not subcategory_name:
            error = "Product subcategory is required."

        # Query for the subcategory_id using the subcategory_name
        if not error:
            subcategory_row = db.execute(
                "SELECT id FROM subcategory WHERE name = ?", (subcategory_name,)
            ).fetchone()

            if subcategory_row is None:
                error = "Invalid subcategory provided."
            else:
                subcategory_id = subcategory_row["id"]
        
        if error is not None:
            flash(error, "error")
        else:
            try:
                # Insert the new product into the database
                db.execute(
                    "INSERT INTO product (name, description, barcode, subcategory_id) VALUES (?, ?, ?, ?)",
                    (name, description, barcode, subcategory_id)
                )
                db.commit()
                flash("Product added successfully!", "success")
                return redirect(url_for("index.add_product")) # Redirect to the same page after success
            except db.IntegrityError:
                # Handle cases where the barcode might already exist (if it's a unique field)
                error = f"Barcode '{barcode}' is already in use."
                flash(error, "error")

    # This part handles the 'GET' request and renders the form
    db = get_db()
    # Fetch categories and subcategories to populate a dropdown menu in the form
    data = db.execute(
        "SELECT p.id as id, p.name as product, p.description as description, p.barcode as barcode, c.name as category, s.name as subcategory FROM product p JOIN subcategory s ON p.subcategory_id = s.id JOIN category c ON s.category_id = c.id ORDER BY c.name, s.name"
    ).fetchall()
    
    # Pass the data to the template to build the subcategory dropdown
    return render_template("management/product.html", data=data)