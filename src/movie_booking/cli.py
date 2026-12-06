"""Small demo so the installed package can be executed.

Run after installation with either:
    movie-booking
    python -m movie_booking
"""
from movie_booking import __version__
from movie_booking.booking_system import BookingSystem
from movie_booking.customer import Customer
from movie_booking.movie import Movie


def main():
    print(f"Movie Booking System v{__version__}")
    movie = Movie("The Batman", 20)
    system = BookingSystem()

    print(f"Movie: {movie.title} | seats available: {movie.available_seats}")

    adult = Customer("John", 25)
    print(f"\n{adult.name} (age {adult.age}) books 2 tickets...")
    print(system.book_ticket(adult, movie, 2))
    print(f"Seats remaining: {movie.available_seats}")

    child = Customer("Tim", 10)
    print(f"\n{child.name} (age {child.age}) books 1 ticket...")
    print(system.book_ticket(child, movie, 1))
    print(f"Seats remaining: {movie.available_seats}")


if __name__ == "__main__":
    main()
