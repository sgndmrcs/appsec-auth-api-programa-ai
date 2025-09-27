from app import create_app
from app.extensions import db
from app.models import User

application = create_app()

@application.shell_context_processor
def ctx():
    return {"db": db, "app": application, "User": User}

# Para compatibilidade com o Flask CLI
app = application