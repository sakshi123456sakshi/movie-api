from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy import select, func
from app.models.movie import Movie

class MovieDAO:
    def __init__(self, session: Session):
        self.session = session

    def list(self, offset: int, limit: int) -> List[Movie]:
        stmt = select(Movie).offset(offset).limit(limit)
        return list(self.session.execute(stmt).scalars().all())

    def count(self) -> int:
        return self.session.execute(select(func.count()).select_from(Movie)).scalar_one()

    def get(self, movie_id: str) -> Optional[Movie]:
        return self.session.get(Movie, movie_id)

    def create(self, *, title: str, director: str | None, release_year: int | None, genre: str | None, rating: float | None) -> Movie:
        m = Movie(title=title, director=director, release_year=release_year, genre=genre, rating=rating)
        self.session.add(m)
        self.session.flush()
        return m

    def update(self, movie: Movie, *, title: str | None = None, director: str | None = None, release_year: int | None = None, genre: str | None = None, rating: float | None = None) -> Movie:
        if title is not None:
            movie.title = title
        if director is not None:
            movie.director = director
        if release_year is not None:
            movie.release_year = release_year
        if genre is not None:
            movie.genre = genre
        if rating is not None:
            movie.rating = rating
        self.session.add(movie)
        self.session.flush()
        return movie

    def delete(self, movie: Movie) -> None:
        self.session.delete(movie)
        self.session.flush()
