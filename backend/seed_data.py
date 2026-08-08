"""
Database Seed Script
Run: python seed_data.py
Seeds the database with 22+ Sanskrit meters and creates the admin user.
"""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.database import SessionLocal, create_tables
from app.models.chandas import Chandas
from app.models.user import User
from app.core.security import get_password_hash
from app.core.config import settings
from app.utils.chandas_data import CHANDAS_DATA


def seed_chandas(db):
    existing = db.query(Chandas).count()
    if existing > 0:
        print(f"[SEED] Chandas table already has {existing} records. Skipping.")
        return

    print("[SEED] Inserting chandas records...")
    for i, data in enumerate(CHANDAS_DATA, 1):
        chandas = Chandas(**data)
        db.add(chandas)
        print(f"  [{i:2d}] {data['name']} ({data['syllables_per_pada']} syl/pāda)")

    db.commit()
    print(f"[SEED] OK: {len(CHANDAS_DATA)} meters inserted.")


def seed_admin(db):
    existing = db.query(User).filter(
        (User.role == "admin") | (User.role == "superadmin") | (User.email == settings.FIRST_ADMIN_EMAIL)
    ).first()
    if existing:
        print(f"[SEED] Admin user already exists: {existing.email}. Skipping.")
        return

    admin = User(
        email=settings.FIRST_ADMIN_EMAIL,
        username="chandas_admin",
        full_name="Chandas Administrator",
        hashed_password=get_password_hash(settings.FIRST_ADMIN_PASSWORD),
        role="superadmin",
        is_active=True,
        is_verified=True,
    )
    db.add(admin)
    db.commit()
    print(f"[SEED] OK: Admin user created: {settings.FIRST_ADMIN_EMAIL}")
    print(f"[SEED]    Password: {settings.FIRST_ADMIN_PASSWORD}")
    print(f"[SEED]    NOTE: Change this password immediately after first login!")


def main():
    print("[SEED] Creating database tables...")
    create_tables()
    print("[SEED] Tables created.")

    db = SessionLocal()
    try:
        seed_admin(db)
        seed_chandas(db)
        print("[SEED] OK: Database seeding complete!")
    finally:
        db.close()


if __name__ == "__main__":
    main()
