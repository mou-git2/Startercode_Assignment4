# Acceptance Test Scenarios

Feature: Movie Ticket Booking

Business rules covered: (1) age 13+, (2) quantity > 0, (3) not more than available seats,
(4) successful booking reduces seats, (5) sold-out movies reject bookings.

## Successful scenarios

### Scenario 1 - Successful Booking  (rules 1, 2, 3, 4)
Given a movie has 20 available seats
And a customer is 25 years old
When the customer books 2 tickets
Then the booking should succeed
And 18 seats should remain

### Scenario 2 - Successful Single Ticket Booking  (rules 2, 4)
Given a movie has 10 available seats
And a customer is 30 years old
When the customer books 1 ticket
Then the booking should succeed
And 9 seats should remain

### Scenario 3 - Customer Exactly 13 Can Book  (rule 1, boundary)
Given a movie has 20 available seats
And a customer is 13 years old
When the customer books 1 ticket
Then the booking should succeed
And 19 seats should remain

## Failure scenarios

### Scenario 4 - Underage Customer  (rule 1)
Given a movie has 20 available seats
And a customer is 10 years old
When the customer attempts to book 1 ticket
Then the booking should fail
And the message should be "Customer does not meet age requirement"
And 20 seats should remain

### Scenario 5 - Invalid Ticket Quantity  (rule 2)
Given a movie has 20 available seats
And a customer is 25 years old
When the customer attempts to book 0 tickets
Then the booking should fail
And the message should be "Invalid ticket quantity"
And 20 seats should remain

### Scenario 6 - Not Enough Seats Available  (rule 3)
Given a movie has 5 available seats
And a customer is 25 years old
When the customer attempts to book 10 tickets
Then the booking should fail
And the message should be "Not enough seats available"
And 5 seats should remain

### Scenario 7 - Sold Out Movie  (rule 5)
Given a movie has 0 available seats
And a customer is 25 years old
When the customer attempts to book 1 ticket
Then the booking should fail
And the message should be "Movie sold out"
And 0 seats should remain

### Scenario 8 - Movie Sells Out Then Rejects Next Booking  (rules 4, 5)
Given a movie has 2 available seats
And a customer is 25 years old
When the customer books 2 tickets
Then the booking should succeed
And 0 seats should remain
When the customer attempts to book 1 more ticket
Then the booking should fail
And the message should be "Movie sold out"
