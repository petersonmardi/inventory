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

bp = Blueprint("index", __name__)

@bp.route("/")
def index():
    db = get_db()
    data = db.execute(
        # "SELECT c.name as category, s.name as subcategory FROM category c JOIN subcategory s ON c.id = s.category_id ORDER BY c.name, s.name"
        "SELECT p.id as id, p.name as product, p.description as description, p.barcode as barcode, c.name as category, s.name as subcategory FROM product p JOIN subcategory s ON p.subcategory_id = s.id JOIN category c ON s.category_id = c.id ORDER BY c.name, s.name"
      ).fetchall()
    return render_template("management/index.html", data=data)

@bp.route("/product")
def product():
    db = get_db()
    data = db.execute(
        # "SELECT c.name as category, s.name as subcategory FROM category c JOIN subcategory s ON c.id = s.category_id ORDER BY c.name, s.name"
        "SELECT p.id as id, p.name as product, p.description as description, p.barcode as barcode, c.name as category, s.name as subcategory FROM product p JOIN subcategory s ON p.subcategory_id = s.id JOIN category c ON s.category_id = c.id ORDER BY c.name, s.name"
      ).fetchall()
    return render_template("management/product.html", data=data)

@bp.route("/add_category_subcategory", methods=("POST","GET"))
@login_required
def add_category_subcategory():
    if request.method == "POST":
        category = request.form["category"].strip() # .strip() to remove leading/trailing whitespace
        subcategory = request.form["subcategory"].strip() # .strip() to remove leading/trailing whitespace
        db = get_db()
        error = None
        
        if not category:
            error = "Category is required."
        elif not subcategory:
            error = "Subcategory is required."
                       
        if error is None:
            category_row = db.execute("SELECT * FROM category WHERE name = ?", (category,)).fetchone()
            category_id = None

            if category_row is None:
                # Category does not exist, insert it
                try:
                    db.execute("INSERT INTO category (name) VALUES (?)", (category,))
                    db.commit()
                    
                except db.IntegrityError: # Catch specific integrity error for unique constraint
                    error = f"An error occurred while adding the category '{category}'."
                    # This specific error might indicate a race condition or a unique constraint not caught by fetchone
                    # But for simplicity, we assume the fetchone check is usually sufficient.
                except Exception as e:
                    error = f"An unexpected error occurred: {e}"
            else:
                # Category already exists, get its ID
                category_id = category_row["id"]
            
            if error is None and category_id is not None:
                try:
                    db.execute("INSERT INTO subcategory (name, category_id) VALUES (?,?)", (subcategory, category_id))
                    db.commit()
                    return redirect(url_for("index.index"))
                except db.IntegrityError: # Catch specific integrity error for unique constraint on subcategory
                    error = f"Subcategory '{subcategory}' already exists under category '{category}'."
                except Exception as e:
                    error = f"An unexpected error occurred: {e}"
        
        flash(error)

    return render_template("management/create.html")


# @bp.route("/add_item", methods=("GET", "POST"))
# @login_required
# def add_item():
#     if request.method == "POST":
#         # Get data from the form
#         name = request.form["name"].strip()
#         description = request.form["description"].strip()
#         barcode = request.form["barcode"].strip()
#         subcategory_name = request.form["subcategory"].strip()

#         subcategory_id = None

#         db = get_db()
#         error = None

#         # Basic form validation
#         if not name:
#             error = "Product name is required."
#         elif not subcategory_name:
#             error = "Product subcategory is required."

#         # Query for the subcategory_id using the subcategory_name
#         if not error:
#             subcategory_row = db.execute(
#                 "SELECT id FROM subcategory WHERE name = ?", (subcategory_name,)
#             ).fetchone()

#             if subcategory_row is None:
#                 error = "Invalid subcategory provided."
#             else:
#                 subcategory_id = subcategory_row["id"]
        
#         if error is not None:
#             flash(error, "error")
#         else:
#             try:
#                 # Insert the new product into the database
#                 db.execute(
#                     "INSERT INTO product (name, description, barcode, subcategory_id) VALUES (?, ?, ?, ?)",
#                     (name, description, barcode, subcategory_id)
#                 )
#                 db.commit()
#                 flash("Product added successfully!", "success")
#                 return redirect(url_for("index.add_product")) # Redirect to the same page after success
#             except db.IntegrityError:
#                 # Handle cases where the barcode might already exist (if it's a unique field)
#                 error = f"Barcode '{barcode}' is already in use."
#                 flash(error, "error")

#     # This part handles the 'GET' request and renders the form
#     db = get_db()
#     # Fetch categories and subcategories to populate a dropdown menu in the form
#     data = db.execute(
#         "SELECT p.id as id, p.name as product, p.description as description, p.barcode as barcode, c.name as category, s.name as subcategory FROM product p JOIN subcategory s ON p.subcategory_id = s.id JOIN category c ON s.category_id = c.id ORDER BY c.name, s.name"
#     ).fetchall()
    
#     # Pass the data to the template to build the subcategory dropdown
#     return render_template("management/product.html", data=data)