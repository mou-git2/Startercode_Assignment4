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


def test_invalid_ticket_quantity():
    driver = BookingDriver()

    driver.create_movie("The Batman", 20)
    driver.create_customer("John", 25)

    result = driver.book_tickets(0)

    assert not result["success"]


def test_not_enough_seats():
    driver = BookingDriver()

    driver.create_movie("The Batman", 5)
    driver.create_customer("John", 25)

    result = driver.book_tickets(10)

    assert not result["success"]