from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.dao.movie_dao import MovieDAO
from app.schemas.movie import MovieCreate, MovieUpdate

class MovieService:
    def __init__(self, session: Session):
        self.dao = MovieDAO(session)

    def list_movies(self, page: int, page_size: int):
        if page <= 0 or page_size <= 0:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="page and page_size must be positive integers")
        total = self.dao.count()
        offset = (page - 1) * page_size
        items = self.dao.list(offset=offset, limit=page_size)
        return {
            "items": [
                {
                    "id": m.id,
                    "title": m.title,
                    "director": m.director,
                    "releaseYear": m.release_year,
                    "genre": m.genre,
                    "rating": m.rating,
                }
                for m in items
            ],
            "meta": {
                "page": page,
                "page_size": page_size,
                "total": total,
                "pages": (total + page_size - 1) // page_size if page_size else 0,
            },
        }

    def get_movie(self, movie_id: str):
        m = self.dao.get(movie_id)
        if not m:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Movie not found")
        return {
            "id": m.id,
            "title": m.title,
            "director": m.director,
            "releaseYear": m.release_year,
            "genre": m.genre,
            "rating": m.rating,
        }

    def create_movie(self, payload: MovieCreate):
        m = self.dao.create(
            title=payload.title,
            director=payload.director,
            release_year=payload.releaseYear,
            genre=payload.genre,
            rating=payload.rating,
        )
        return {
            "id": m.id,
            "title": m.title,
            "director": m.director,
            "releaseYear": m.release_year,
            "genre": m.genre,
            "rating": m.rating,
        }

    def update_movie(self, movie_id: str, payload: MovieUpdate):
        m = self.dao.get(movie_id)
        if not m:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Movie not found")
        m = self.dao.update(
            m,
            title=payload.title,
            director=payload.director,
            release_year=payload.releaseYear,
            genre=payload.genre,
            rating=payload.rating,
        )
        return {
            "id": m.id,
            "title": m.title,
            "director": m.director,
            "releaseYear": m.release_year,
            "genre": m.genre,
            "rating": m.rating,
        }

    def delete_movie(self, movie_id: str):
        m = self.dao.get(movie_id)
        if not m:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Movie not found")
        self.dao.delete(m)
