from flask import Flask
import os

def create_app(test_config=None):
    app = Flask(__name__, instance_relative_config=True)

    app.config.from_mapping(
        SECRET_KEY=os.urandom(32),
        DATABASE=os.path.join(app.instance_path,"inventory.sqlite"),
    )
    
    if test_config is None:
        app.config.from_pyfile("config.py", silent=True)
    else:
        app.config.from_mapping(test_config)
    
    try:
        os.makedirs(app.instance_path)
    except OSError:
        pass

    from . import db
    db.init_app(app)

    @app.route('/hello')
    def hello():
        return "Hello, World!"

    from .routes.auth import auth
    app.register_blueprint(auth.bp)
    
    from .routes import index
    app.register_blueprint(index.bp)
    app.add_url_rule("/", endpoint="index")
    
    from .routes.crud import delete
    app.register_blueprint(delete.bp_delete)
    
    from .routes.crud import update
    app.register_blueprint(update.bp_update)

    from .routes.crud import add_item
    app.register_blueprint(add_item.bp_add_item)

    return app
