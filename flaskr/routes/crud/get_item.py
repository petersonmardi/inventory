from werkzeug.exceptions import abort
from flaskr.db import get_db

def get_item(id, check_product=True):
    db = get_db()
    item = db.execute(
        "SELECT p.id as id, p.name as product, p.description as description, p.barcode as barcode, c.name as category, s.name as subcategory FROM product p JOIN subcategory s ON p.subcategory_id = s.id JOIN category c ON s.category_id = c.id WHERE p.id = ?",
        (id,)
    ).fetchone()

    if item is None:
        abort(404, f"Item with id {id} does not exist.")
    
    if check_product and item["product"] is None:
        abort(404, f"Product with id {id} does not exist.")
    
    return item