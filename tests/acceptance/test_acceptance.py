"""Automated acceptance tests (Given / When / Then).

Each test mirrors a scenario in acceptance_scenarios.md and talks only to the
Application Driver, never to the domain classes.
"""
import pytest

from drivers.booking_driver import BookingDriver


@pytest.fixture
def app():
    return BookingDriver()


# ----------------------------------------------------------- success scenarios
def test_scenario_1_successful_booking(app):
    # Given a movie has 20 available seats
    app.given_a_movie_with_seats(20)
    # And a customer is 25 years old
    app.given_a_customer_aged(25)
    # When the customer books 2 tickets
    app.when_the_customer_books(2)
    # Then the booking should succeed
    app.then_the_booking_succeeds()
    # And 18 seats should remain
    app.then_seats_remaining_are(18)


def test_scenario_2_successful_single_ticket_booking(app):
    # Given a movie has 10 available seats
    app.given_a_movie_with_seats(10)
    # And a customer is 30 years old
    app.given_a_customer_aged(30)
    # When the customer books 1 ticket
    app.when_the_customer_books(1)
    # Then the booking should succeed
    app.then_the_booking_succeeds()
    # And 9 seats should remain
    app.then_seats_remaining_are(9)


def test_scenario_3_customer_exactly_13_can_book(app):
    # Given a movie has 20 available seats
    app.given_a_movie_with_seats(20)
    # And a customer is 13 years old
    app.given_a_customer_aged(13)
    # When the customer books 1 ticket
    app.when_the_customer_books(1)
    # Then the booking should succeed
    app.then_the_booking_succeeds()
    # And 19 seats should remain
    app.then_seats_remaining_are(19)


# ----------------------------------------------------------- failure scenarios
def test_scenario_4_underage_customer(app):
    # Given a movie has 20 available seats
    app.given_a_movie_with_seats(20)
    # And a customer is 10 years old
    app.given_a_customer_aged(10)
    # When the customer attempts to book 1 ticket
    app.when_the_customer_books(1)
    # Then the booking should fail
    app.then_the_booking_fails()
    # And the message should be "Customer does not meet age requirement"
    app.then_the_message_is("Customer does not meet age requirement")
    # And all 20 seats should remain
    app.then_seats_remaining_are(20)


def test_scenario_5_invalid_ticket_quantity(app):
    # Given a movie has 20 available seats
    app.given_a_movie_with_seats(20)
    # And a customer is 25 years old
    app.given_a_customer_aged(25)
    # When the customer attempts to book 0 tickets
    app.when_the_customer_books(0)
    # Then the booking should fail
    app.then_the_booking_fails()
    # And the message should be "Invalid ticket quantity"
    app.then_the_message_is("Invalid ticket quantity")
    # And all 20 seats should remain
    app.then_seats_remaining_are(20)


def test_scenario_6_not_enough_seats_available(app):
    # Given a movie has 5 available seats
    app.given_a_movie_with_seats(5)
    # And a customer is 25 years old
    app.given_a_customer_aged(25)
    # When the customer attempts to book 10 tickets
    app.when_the_customer_books(10)
    # Then the booking should fail
    app.then_the_booking_fails()
    # And the message should be "Not enough seats available"
    app.then_the_message_is("Not enough seats available")
    # And all 5 seats should remain
    app.then_seats_remaining_are(5)


def test_scenario_7_sold_out_movie(app):
    # Given a movie has 0 available seats
    app.given_a_movie_with_seats(0)
    # And a customer is 25 years old
    app.given_a_customer_aged(25)
    # When the customer attempts to book 1 ticket
    app.when_the_customer_books(1)
    # Then the booking should fail
    app.then_the_booking_fails()
    # And the message should be "Movie sold out"
    app.then_the_message_is("Movie sold out")
    # And 0 seats should remain
    app.then_seats_remaining_are(0)


def test_scenario_8_movie_sells_out_then_rejects_next_booking(app):
    # Given a movie has 2 available seats
    app.given_a_movie_with_seats(2)
    # And a customer is 25 years old
    app.given_a_customer_aged(25)
    # When the customer books 2 tickets
    app.when_the_customer_books(2)
    # Then the booking should succeed
    app.then_the_booking_succeeds()
    # And 0 seats should remain
    app.then_seats_remaining_are(0)
    # When the customer attempts to book 1 more ticket
    app.when_the_customer_books(1)
    # Then the booking should fail
    app.then_the_booking_fails()
    # And the message should be "Movie sold out"
    app.then_the_message_is("Movie sold out")
