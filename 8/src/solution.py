from sqlalchemy import select
from sqlalchemy.orm import selectinload

from models import Movie


# BEGIN (write your solution here)
async def get_all_movies(session):
    stmt = (
        select(Movie)
        .options(selectinload(Movie.director))
        .order_by(Movie.title)
    )

    result = await session.execute(stmt)
    movies = result.scalars().all()

    return [
        f"{movie.title} by {movie.director.name}, "
        f"released on {movie.release_date}, "
        f"duration: {movie.duration} min, "
        f"genre: {movie.genre}, rating: {movie.rating}"
        for movie in movies
    ]
# END