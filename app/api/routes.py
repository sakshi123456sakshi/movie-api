from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.db import get_session
from app.schemas.movie import MovieCreate, MovieUpdate
from app.services.movie_service import MovieService

router = APIRouter(prefix="/movies", tags=["Movies"])

def get_service(session: Session = Depends(get_session)):
    return MovieService(session)

@router.get("/", summary="List movies with pagination")
def list_movies(page: int = 1, page_size: int = 10, svc: MovieService = Depends(get_service)):
    return svc.list_movies(page=page, page_size=page_size)

@router.get("/{movie_id}", summary="Get a movie by ID")
def get_movie(movie_id: str, svc: MovieService = Depends(get_service)):
    return svc.get_movie(movie_id)

@router.post("/", status_code=status.HTTP_201_CREATED, summary="Create a new movie")
def create_movie(payload: MovieCreate, svc: MovieService = Depends(get_service)):
    return svc.create_movie(payload)

@router.put("/{movie_id}", summary="Update an existing movie")
def update_movie(movie_id: str, payload: MovieUpdate, svc: MovieService = Depends(get_service)):
    return svc.update_movie(movie_id, payload)

@router.delete("/{movie_id}", status_code=status.HTTP_204_NO_CONTENT, summary="Delete a movie by ID")
def delete_movie(movie_id: str, svc: MovieService = Depends(get_service)):
    svc.delete_movie(movie_id)
    return None
