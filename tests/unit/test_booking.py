from movie_booking.movie import Movie
from movie_booking.customer import Customer
from movie_booking.booking_system import BookingSystem

def test_booking_system_successful_booking():
    res=BookingSystem().book_ticket(Customer('John',25),Movie('The Batman',20),2)
    assert res['success']

def test_booking_system_rejects_underage_customer():
    res=BookingSystem().book_ticket(Customer('Tim',10),Movie('The Batman',20),1)
    assert not res['success']

from drivers.booking_driver import BookingDriver


def test_successful_booking():
    driver = BookingDriver()

    driver.create_movie("The Batman", 20)
    driver.create_customer("John", 25)

    result = driver.book_tickets(2)

    assert result["success"]
    assert driver.movie.available_seats == 18


def test_successful_single_ticket_booking():
    driver = BookingDriver()

    driver.create_movie("The Batman", 10)
    driver.create_customer("Alex", 30)

    result = driver.book_tickets(1)

    assert result["success"]
    assert driver.movie.available_seats == 9


def test_underage_customer():
    driver = BookingDriver()

    driver.create_movie("The Batman", 20)
    driver.create_customer("Tim", 10)

    result = driver.book_tickets(1)

    assert not result["success"]
    assert result["message"] == "Customer does not meet age requirement"


def test_invalid_ticket_quantity():
    driver = BookingDriver()

    driver.create_movie("The Batman", 20)
    driver.create_customer("John", 25)

    result = driver.book_tickets(0)

    assert not result["success"]
    assert result["message"] == "Invalid ticket quantity"


def test_not_enough_seats():
    driver = BookingDriver()

    driver.create_movie("The Batman", 5)
    driver.create_customer("John", 25)

    result = driver.book_tickets(10)

    assert not result["success"]
    assert result["message"] == "Not enough seats available"

from movie_booking.booking_system import BookingSystem
from movie_booking.customer import Customer
from movie_booking.movie import Movie


def test_booking_system_reduces_seats():
    movie = Movie("The Batman", 20)
    BookingSystem().book_ticket(Customer("John", 25), movie, 2)
    assert movie.available_seats == 18


def test_booking_system_sold_out():
    res = BookingSystem().book_ticket(Customer("John", 25), Movie("The Batman", 0), 1)
    assert not res["success"]
    assert res["message"] == "Movie sold out"
