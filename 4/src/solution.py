from sqlalchemy import select

from models import Movie


# BEGIN (write your solution here)
def format_movie(movie):
    return (
        f"{movie.title} by {movie.director}, "
        f"released on {movie.release_date}, "
        f"duration: {movie.duration} min, "
        f"genre: {movie.genre}, rating: {movie.rating}"
    )


def get_all_movies(session):
    stmt = select(Movie).order_by(Movie.title)
    movies = session.scalars(stmt).all()

    return [format_movie(movie) for movie in movies]


def get_movies_by_director(session, director_name):
    stmt = (
        select(Movie)
        .where(Movie.director == director_name)
        .order_by(Movie.release_date)
    )
    movies = session.scalars(stmt).all()

    return [format_movie(movie) for movie in movies]


def get_top_rated_movies(session, n):
    stmt = (
        select(Movie)
        .order_by(Movie.rating.desc())
        .limit(n)
    )
    movies = session.scalars(stmt).all()

    return [format_movie(movie) for movie in movies]
# END

