from datetime import date, timedelta

from sqlalchemy import and_, extract, or_
from sqlalchemy.orm import Session

from app.models import Contact
from app.schemas.contacts import ContactCreate, ContactUpdate


def create_contact(db: Session, contact: ContactCreate) -> Contact:
    db_contact = Contact(**contact.model_dump())
    db.add(db_contact)
    db.commit()
    db.refresh(db_contact)
    return db_contact


def get_contacts(
    db: Session,
    skip: int = 0,
    limit: int = 100,
    query: str | None = None,
) -> list[Contact]:
    stmt = db.query(Contact)
    if query:
        search = f"%{query}%"
        stmt = stmt.filter(
            or_(
                Contact.first_name.ilike(search),
                Contact.last_name.ilike(search),
                Contact.email.ilike(search),
            )
        )
    return stmt.offset(skip).limit(limit).all()


def get_contact(db: Session, contact_id: int) -> Contact | None:
    return db.query(Contact).filter(Contact.id == contact_id).first()


def get_contact_by_email(db: Session, email: str) -> Contact | None:
    return db.query(Contact).filter(Contact.email == email).first()


def update_contact(
    db: Session,
    contact_id: int,
    contact_data: ContactUpdate,
) -> Contact | None:
    db_contact = get_contact(db, contact_id)
    if db_contact is None:
        return None

    update_data = contact_data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_contact, key, value)

    db.commit()
    db.refresh(db_contact)
    return db_contact


def delete_contact(db: Session, contact_id: int) -> Contact | None:
    db_contact = get_contact(db, contact_id)
    if db_contact is None:
        return None

    db.delete(db_contact)
    db.commit()
    return db_contact


def get_upcoming_birthdays(db: Session, days: int = 7) -> list[Contact]:
    today = date.today()
    end_date = today + timedelta(days=days)

    if today.year == end_date.year:
        return (
            db.query(Contact)
            .filter(
                and_(
                    extract("month", Contact.birthday) * 100
                    + extract("day", Contact.birthday)
                    >= today.month * 100 + today.day,
                    extract("month", Contact.birthday) * 100
                    + extract("day", Contact.birthday)
                    <= end_date.month * 100 + end_date.day,
                )
            )
            .all()
        )

    return (
        db.query(Contact)
        .filter(
            or_(
                extract("month", Contact.birthday) * 100
                + extract("day", Contact.birthday)
                >= today.month * 100 + today.day,
                extract("month", Contact.birthday) * 100
                + extract("day", Contact.birthday)
                <= end_date.month * 100 + end_date.day,
            )
        )
        .all()
    )
