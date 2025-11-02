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
from flaskr.routes.crud.get_item import get_item

bp_update = Blueprint("update", __name__)

@bp_update.route('/<int:id>/update', methods=('GET', 'POST'))
@login_required
def update(id):
    item = get_item(id)
    
    if request.method == 'POST':
        name = request.form['name'].strip()
        description = request.form['description'].strip()
        barcode = request.form['barcode'].strip()
        subcategory_name = request.form['subcategory'].strip()

        db = get_db()
        error = None

        if not name:
            error = "Product name is required."
        elif not subcategory_name:
            error = "Product subcategory is required."

        if error is None:
            subcategory_row = db.execute(
                "SELECT id FROM subcategory WHERE name = ?", (subcategory_name,)
            ).fetchone()

            if subcategory_row is None:
                error = "Invalid subcategory provided."
            else:
                subcategory_id = subcategory_row["id"]
                
                try:
                    db.execute(
                        "UPDATE product SET name = ?, description = ?, barcode = ?, subcategory_id = ? WHERE id = ?",
                        (name, description, barcode, subcategory_id, id)
                    )
                    db.commit()
                    flash("Product updated successfully!", "success")
                    return redirect(url_for('index.product'))
                except db.IntegrityError:
                    error = f"Barcode '{barcode}' is already in use."
        
        flash(error, "error")

    return render_template("management/update.html", item=item)
