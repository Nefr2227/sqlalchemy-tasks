from sqlalchemy import select

from models import Director, Movie


# BEGIN (write your solution here)
def get_movies_with_directors(session):
    stmt = (
        select(Movie, Director.name)
        .join(Movie.director)
        .order_by(Movie.title)
    )

    movies = session.execute(stmt).all()

    return [
        f"{movie.title} by {director_name}, "
        f"released on {movie.release_date}, "
        f"duration: {movie.duration} min, "
        f"genre: {movie.genre}, rating: {movie.rating}"
        for movie, director_name in movies
    ]
# END

