"""Application Driver layer for the Movie Ticket Booking System.

The acceptance tests talk ONLY to this class, using business language
(given_/when_/then_). They never import or touch Movie, Customer or
BookingSystem directly. If the application's internals change (class
names, method signatures, return format), only this file needs updating;
the acceptance tests and scenarios stay the same.
"""
from movie_booking.booking_system import BookingSystem
from movie_booking.customer import Customer
from movie_booking.movie import Movie


class BookingDriver:
    def __init__(self):
        self._system = BookingSystem()
        self._movie = None
        self._customer = None
        self._result = None

    # ------------------------------------------------------------------ Given
    def given_a_movie_with_seats(self, seats, title="The Batman"):
        self._movie = Movie(title, seats)
        return self

    def given_a_customer_aged(self, age, name="Customer"):
        self._customer = Customer(name, age)
        return self

    # ------------------------------------------------------------------- When
    def when_the_customer_books(self, tickets):
        self._require_setup()
        self._result = self._system.book_ticket(self._customer, self._movie, tickets)
        return self

    # ------------------------------------------------------------------- Then
    def then_the_booking_succeeds(self):
        assert self._result is not None, "No booking has been attempted"
        assert self._result["success"] is True, (
            f"Expected success but got: {self._result['message']}"
        )
        return self

    def then_the_booking_fails(self):
        assert self._result is not None, "No booking has been attempted"
        assert self._result["success"] is False, "Expected the booking to fail"
        return self

    def then_the_message_is(self, expected):
        assert self._result["message"] == expected, (
            f"Expected message {expected!r} but got {self._result['message']!r}"
        )
        return self

    def then_seats_remaining_are(self, expected):
        assert self.seats_remaining == expected, (
            f"Expected {expected} seats but {self.seats_remaining} remain"
        )
        return self

    # ------------------------------------------------------- read-only helpers
    @property
    def seats_remaining(self):
        return self._movie.available_seats

    @property
    def last_message(self):
        return self._result["message"]

    # ------------------------------------------------------------- internals
    def _require_setup(self):
        if self._movie is None or self._customer is None:
            raise RuntimeError("Set up a movie and a customer (Given) before booking (When)")

    # ------------- backward-compatible helpers (used by the older unit tests)
    def create_movie(self, title, seats):
        return self.given_a_movie_with_seats(seats, title)

    def create_customer(self, name, age):
        return self.given_a_customer_aged(age, name)

    def book_tickets(self, count):
        self.when_the_customer_books(count)
        return self._result

    @property
    def movie(self):
        return self._movie

    @property
    def customer(self):
        return self._customer

    @property
    def result(self):
        return self._result
