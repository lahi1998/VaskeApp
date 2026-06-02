from models.user import User

def validate_login(username, password):
    user = User.query.filter_by(username=username).first()

    if user and user.password == password:
        return user.role

    return None