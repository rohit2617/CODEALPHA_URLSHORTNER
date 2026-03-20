from . import db
import string
import random

class URL(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    short_code = db.Column(db.String(8), unique=True, nullable=False)
    original_url = db.Column(db.String(2048), nullable=False)
    created_at = db.Column(db.DateTime, server_default=db.func.now())

    @staticmethod
    def generate_short_code(length=6):
        """Generate unique 6-character short code"""
        chars = string.ascii_letters + string.digits
        while True:
            code = ''.join(random.choice(chars) for _ in range(length))
            if not URL.query.filter_by(short_code=code).first():
                return code