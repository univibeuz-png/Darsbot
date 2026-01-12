from data.config import ADMINS


def check_admin(user_id):
    if str(user_id) in ADMINS:
        return True
    return False
