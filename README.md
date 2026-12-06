# Movie Ticket Booking System

CSCN73010 Assignment 4 - packaging and automated acceptance testing.

## Install from the built wheel (clean virtual environment)
    python -m venv clean-env
    clean-env\Scripts\activate
    pip install dist\movie_booking_system-1.0.0-py3-none-any.whl
    movie-booking

## Run the tests (from the repository root)
    pip install pytest
    python -m pytest

## Build
    python -m pip install build
    python -m build
