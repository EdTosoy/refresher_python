"""Functions used in preparing Guido's gorgeous lasagna.

Learn about Guido, the creator of the Python language:
https://en.wikipedia.org/wiki/Guido_van_Rossum

This is a module docstring, used to describe the functionality
of a module and its functions and/or classes.
"""

# Define the expected baking time and preparation time.
EXPECTED_BAKE_TIME = 40
PREPARATION_TIME = 2


def bake_time_remaining(elapsed_bake_time: int) -> int:
    """Calculate the bake time remaining.

    Parameters:
        elapsed_bake_time (int): The baking time already elapsed.

    Returns:
        int: The remaining bake time in minutes.

    Calculate how many minutes the lasagna still needs to bake
    based on the EXPECTED_BAKE_TIME.
    """
    return EXPECTED_BAKE_TIME - elapsed_bake_time


def preparation_time_in_minutes(number_of_layers: int) -> int:
    """Calculate the preparation time.

    Parameters:
        number_of_layers (int): The number of lasagna layers.

    Returns:
        int: The preparation time in minutes.

    Each layer takes PREPARATION_TIME minutes to prepare.
    """
    return number_of_layers * PREPARATION_TIME


def elapsed_time_in_minutes(number_of_layers: int, elapsed_bake_time: int) -> int:
    """Calculate the total elapsed cooking time.

    Parameters:
        number_of_layers (int): The number of lasagna layers.
        elapsed_bake_time (int): The time the lasagna has been baking.

    Returns:
        int: The total elapsed time in minutes.

    Add the preparation time and the elapsed baking time.
    """
    return preparation_time_in_minutes(number_of_layers) + elapsed_bake_time
