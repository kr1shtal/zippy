from pathlib import Path

from app.core.config import PUBLIC_BASE_URL
from app.core.utils import generate_code
from app.db import crud
from app.db.database import get_db
from app.schemas.schemas import LinkCreate, LinkResponse
from fastapi import APIRouter, Depends, Form, HTTPException, Request, status
from fastapi.responses import RedirectResponse, Response
from fastapi.templating import Jinja2Templates
from pydantic import ValidationError
from sqlalchemy.orm import Session

router = APIRouter()
templates = Jinja2Templates(directory=Path(__file__).resolve().parents[1] / "templates")


@router.get("/")
async def root(request: Request):
    return templates.TemplateResponse(request=request, name="index.html")


@router.post("/shorten")
async def encode_link(
    request: Request,
    long_url: str = Form(),
    db: Session = Depends(get_db),
):
    try:
        link_data = LinkCreate(long_url=long_url)
    except ValidationError:
        return templates.TemplateResponse(
            request=request,
            name="index.html",
            context={"error": "Enter a valid URL, including http:// or https://."},
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        )

    long_url = str(link_data.long_url)
    saved_link = crud.get_link_by_long_url(db, long_url)

    if saved_link is None:
        code = generate_code()
        while crud.get_link_by_code(db, code) is not None:
            code = generate_code()
        saved_link = crud.create_link(db, link_data, code)

    short_link = f"{PUBLIC_BASE_URL}/{saved_link.short_url}"

    return templates.TemplateResponse(
        request=request,
        name="result.html",
        context={"result": short_link},
    )


@router.get("/links", response_model=list[LinkResponse])
async def show_links(request: Request, db: Session = Depends(get_db)):
    links = crud.get_links(db)

    return templates.TemplateResponse(
        request=request,
        name="links.html",
        context={"links": links},
    )


@router.get("/{short_link}")
async def decode_link(short_link: str, db: Session = Depends(get_db)):
    if short_link == "favicon.ico":
        return Response(status_code=status.HTTP_204_NO_CONTENT)

    link = crud.get_link_by_code(db, short_link)
    if link is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Short link not found"
        )

    return RedirectResponse(
        link.long_url, status_code=status.HTTP_307_TEMPORARY_REDIRECT
    )
