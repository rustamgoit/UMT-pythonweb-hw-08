from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.database.db import get_db
from app.repository import contacts as repository_contacts
from app.schemas.contacts import ContactCreate, ContactResponse, ContactUpdate

router = APIRouter(prefix="/contacts", tags=["contacts"])


@router.post(
    "/",
    response_model=ContactResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_contact(contact: ContactCreate, db: Session = Depends(get_db)):
    existing_contact = repository_contacts.get_contact_by_email(db, contact.email)
    if existing_contact:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Contact with this email already exists",
        )
    return repository_contacts.create_contact(db, contact)


@router.get("/", response_model=list[ContactResponse])
def get_contacts(
    skip: int = 0,
    limit: int = Query(default=100, ge=1, le=500),
    query: str | None = Query(
        default=None,
        description="Search by first name, last name or email",
    ),
    db: Session = Depends(get_db),
):
    return repository_contacts.get_contacts(db, skip, limit, query)


@router.get("/birthdays", response_model=list[ContactResponse])
def get_birthdays(db: Session = Depends(get_db)):
    return repository_contacts.get_upcoming_birthdays(db, days=7)


@router.get("/{contact_id}", response_model=ContactResponse)
def get_contact(contact_id: int, db: Session = Depends(get_db)):
    contact = repository_contacts.get_contact(db, contact_id)
    if contact is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Contact not found",
        )
    return contact


@router.put("/{contact_id}", response_model=ContactResponse)
def update_contact(
    contact_id: int,
    contact_data: ContactUpdate,
    db: Session = Depends(get_db),
):
    current_contact = repository_contacts.get_contact(db, contact_id)
    if current_contact is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Contact not found",
        )

    if contact_data.email and contact_data.email != current_contact.email:
        existing_contact = repository_contacts.get_contact_by_email(db, contact_data.email)
        if existing_contact:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Contact with this email already exists",
            )

    return repository_contacts.update_contact(db, contact_id, contact_data)


@router.delete("/{contact_id}", response_model=ContactResponse)
def delete_contact(contact_id: int, db: Session = Depends(get_db)):
    contact = repository_contacts.delete_contact(db, contact_id)
    if contact is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Contact not found",
        )
    return contact
