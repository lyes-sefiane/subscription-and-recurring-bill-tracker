#################################################################
# Mr.Lyes SEFIANE                                               #
# ID : A00346067                                                #
# Email : lsefiane@mycambrian.ca                                #
# Program : Cybersecurity Graduate Certificate (CSEC)           #
# Institution : Cambrian College of Applied Arts and Technology #
# Course : CSC-7300 - 90268 - Fundamentals of IT - 202609 - 001 #
# Instructor : Evan POITRAS                                     #
# InputValidator Class                                          #
#################################################################
import logging
import re


class InputValidator:
    """
    Initializes the InputValidator with a logger and valid menu options.

    Args:
        options (dict): A dictionary containing valid menu keys and descriptions.
    """
    def __init__(self, options: dict):
        self.logger = logging.getLogger(self.__class__.__name__)
        self.options = options

    def get_valid_choice(self) -> str:
        """
        Prompts the user until a valid menu option key is entered.

        Returns:
            str: The validated menu option key matching a key in self.options.
        """
        while True:
            _option: str = input("Choose an option: ").strip()
            if _option in self.options:
                return _option
            self.logger.error(f"Invalid option: {_option}.")
            print("Error: Invalid selection. Please enter a valid option (1 - 7)")

    def get_valid_cost(self) -> float:
        """
        Prompts the user for a subscription cost and ensures it is a non-negative number.
        Automatically normalizes commas to decimal points before conversion.

        Returns:
            float: The validated subscription cost (>= 0.0).
        """
        while True:
            try:
                _cost:float = float(input("Cost: $ ").replace(",", ".").strip())
                if _cost >= 0:
                    return _cost
                self.logger.error(f"Non-positive cost entered: {_cost}")
                print("Error: Invalid cost. The value must be greater than 0")
            except ValueError as e:
                self.logger.error(f"Invalid cost. {e}")
                print("Error: Invalid cost. Please enter a positive number (e.g., 15.99).")

    def get_valid_cycle(self) -> str:
        """
        Prompts the user for a billing cycle until 'monthly' or 'annually' is entered.
        Input is normalized to lowercase and stripped of surrounding whitespace.

        Returns:
            str: The validated billing cycle ('monthly' or 'annually').
        """
        while True:
            _cycle:str = input("Cycle (monthly or annually): ").lower().strip()
            if _cycle in ["monthly", "annually"]:
                return _cycle
            self.logger.error(f"Invalid billing cycle entered: {_cycle}")
            print("Error: Invalid cycle. Please enter a valid billing cycle (Monthly or Annually)")

    def get_valid_date(self) -> str:
        """
        Prompts the user for a renewal date matching the YYYY-MM-DD format.

        Returns:
            str: The validated date string formatted as 'YYYY-MM-DD'.
        """
        _regex = re.compile("^[0-9]{4}-[0-9]{2}-[0-9]{2}$")
        while True:
            _date:str = input("Renewal date (YYYY-MM-DD): ").strip()
            if _regex.match(_date):
                return _date
            self.logger.error(f"Invalid date entered: {_date}")
            print("Error: Invalid date. Please enter a valid date ('YYYY-MM-DD')")