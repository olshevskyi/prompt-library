from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app import crud, models, schemas
from app.database import get_db

router = APIRouter(prefix="/prompts", tags=["prompts"])
DbSession = Annotated[Session, Depends(get_db)]


def get_prompt_or_404(prompt_id: int, db: DbSession) -> models.Prompt:
    prompt = crud.get_prompt(db, prompt_id)
    if prompt is None:
        raise HTTPException(status_code=404, detail="Prompt not found")
    return prompt


PromptOr404 = Annotated[models.Prompt, Depends(get_prompt_or_404)]


@router.post("", response_model=schemas.PromptRead, status_code=201)
def create_prompt(prompt: schemas.PromptCreate, db: DbSession):
    return crud.create_prompt(db, prompt)


@router.get("", response_model=list[schemas.PromptRead])
def get_prompts(
    db: DbSession,
    category: str | None = None,
    favorite: bool | None = None,
    tag: str | None = None,
    limit: Annotated[int, Query(ge=1, le=100)] = 50,
    offset: Annotated[int, Query(ge=0)] = 0,
):
    return crud.get_prompts(db, category, favorite, tag, limit, offset)


@router.get("/{prompt_id}", response_model=schemas.PromptRead)
def get_prompt(prompt: PromptOr404):
    return prompt


@router.patch("/{prompt_id}", response_model=schemas.PromptRead)
def update_prompt(db_prompt: PromptOr404, prompt: schemas.PromptUpdate, db: DbSession):
    return crud.update_prompt(db, db_prompt, prompt)


@router.delete("/{prompt_id}", status_code=204)
def delete_prompt(db_prompt: PromptOr404, db: DbSession):
    crud.delete_prompt(db, db_prompt)
