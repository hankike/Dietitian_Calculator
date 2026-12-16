import pandas as pd


def convert_height(height):
    # Removing the ' or " parts
    try:
        height = height.strip()

        # Handle multiple characters
        height = height.replace("’", "'")
        height = height.replace("′", "'")

        feet, inches = height.split("'")

        feet = int(feet.strip())
        inches = int(inches.replace('"', '').strip())

        # In case error in input
        if feet < 0 or inches < 0 or inches >= 12:
            return None

        return (feet * 12) + inches

    except (ValueError, AttributeError):
        return None


def ideal_body_weight(gender, height):
    # In case height is under 5 feet
    if height < 60:
        return "Sorry, you have to do this manually. Womp womp."

    # Calculating female IDW
    if gender.lower() == "female":
        return 100 + (5 * (height - 60))

    # Calculating male IDW
    elif gender.lower() == "male":
        return 106 + (6 * (height - 60))

    # SOrry, no woke here
    else:
        return "Invalid gender. Please enter male or female."


def adjusted_body_weight(current_weight, ideal_weight):
    # Finding the adjusted body weight with our known variables
    return ideal_weight + ((current_weight - ideal_weight) / 4)
