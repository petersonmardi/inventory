from flask import (
  Blueprint,
  url_for,
  redirect,
  flash,
  g
  )

from flaskr.routes.auth.auth import login_required
from flaskr.db import get_db

bp_delete = Blueprint("delete", __name__)

@bp_delete.route('/<int:id>/delete', methods=('DELETE',))
@login_required
def delete(id):
    db = get_db()
    db.execute("DELETE FROM product WHERE id = ?", (id,))
    db.commit()
    flash("Product deleted successfully!", "success")
    return redirect(url_for('index.index'))