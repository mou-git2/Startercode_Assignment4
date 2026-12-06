Feature: Movie Ticket Booking
Scenario: Successful booking
Given a movie has 20 seats
And a customer is 25 years old
When 2 tickets are booked
Then booking succeeds

Scenario: Underage customer
Scenario: Invalid ticket quantity
Scenario: Insufficient seats
Scenario: Sold out movie

# Acceptance Test Scenarios

## Scenario 1 - Successful Booking

Given a movie has 20 available seats
And a customer is 25 years old 
When the customer books 2 tickets 
Then the booking should succeed 
And 18 seats should remain

## Scenario 2 - Successful Single Ticket Booking

Given a movie has 10 available seats
And a customer is 30 years old
When the customer books 1 ticket
Then the booking should succeed
And 9 seats should remain

## Scenario 3 - Underage Customer

Given a movie has 20 available seats
And a customer is 10 years old
When the customer attempts to book 1 ticket
Then the booking should fail
And the message should be "Customer does not meet age requirement"

## Scenario 4 - Invalid Ticket Quantity

Given a movie has 20 available seats
And a customer is 25 years old
When the customer attempts to book 0 tickets
Then the booking should fail
And the message should be "Invalid ticket quantity"

## Scenario 5 - Not Enough Seats Available

Given a movie has 5 available seats
And a customer is 25 years old
When the customer attempts to book 10 tickets
Then the booking should fail
And the message should be "Not enough seats available"