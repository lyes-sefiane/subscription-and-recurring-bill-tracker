#################################################################
# Mr.Lyes SEFIANE                                               #
# ID : A00346067                                                #
# Email : lsefiane@mycambrian.ca                                #
# Program : Cybersecurity Graduate Certificate (CSEC)           #
# Institution : Cambrian College of Applied Arts and Technology #
# Course : CSC-7300 - 90268 - Fundamentals of IT - 202609 - 001 #
# Instructor : Evan POITRAS                                     #
# Subscription Class                                            #
#################################################################


class Subscription:
    """Represents an individual recurring subscription or bill."""

    name:str
    cost:float
    cycle:str
    renewal_date:str
    category:str
    is_active:bool

    def __init__ (self, name:str="", cost:float= 0.0, cycle:str="", renewal_date:str="", category:str="", is_active:bool=True):
        """
        Initializes a new Subscription instance with its billing details.

        Args:
            name (str): Name of the service or subscription. Defaults to "".
            cost (float): Billing amount per cycle. Defaults to 0.0.
            cycle (str): Billing frequency ('monthly' or 'annually'). Defaults to "".
            renewal_date (str): Next scheduled billing date ('YYYY-MM-DD'). Defaults to "".
            category (str): Spending category (e.g., 'Entertainment', 'Utilities'). Defaults to "".
            is_active (bool): Current subscription status. Defaults to True.
        """
        self.name = name
        self.cost = cost
        self.cycle = cycle
        self.renewal_date = renewal_date
        self.category = category
        self.is_active = is_active

    def get_monthly_cost(self) -> float:
        """
        Calculates the monthly cost of the subscription.

        Returns:
            float: The monthly cost (divides annual cost by 12 if billed annually).
        """
        return self.cost if self.cycle.lower() == "monthly" else self.cost / 12

    def get_annual_cost(self) -> float:
        """
        Calculates the annual cost of the subscription.

        Returns:
            float: The annual cost (multiplies monthly cost by 12 if billed monthly).
        """
        return self.cost if self.cycle.lower() == "annually" else self.cost * 12

    def cancel(self):
        """Marks the subscription as inactive."""
        self.is_active = False

    def to_dict(self) -> dict:
        """
        Serializes the subscription attributes into a dictionary for JSON storage.

        Returns:
            dict: A shallow copy of the subscription's attribute dictionary.
        """
        return vars(self).copy()

    def from_dict(self, data: dict) -> Subscription:
        """
        Populates the subscription attributes from a dictionary.

        Args:
            data (dict): Dictionary containing subscription keys and values.

        Returns:
            Subscription: The updated Subscription instance.
        """
        self.name = data["name"]
        self.cost = data["cost"]
        self.cycle = data["cycle"]
        self.renewal_date = data["renewal_date"]
        self.category = data["category"]
        self.is_active = data["is_active"]
        return self

    def __eq__(self, other: object) -> bool:
        """
        Compares two Subscription objects for equality based on their service name.

        Args:
            other (object): The object to compare against.

        Returns:
            bool: True if both objects are Subscriptions with matching names, False otherwise.
        """
        if not isinstance(other, Subscription):
            return False
        return self.name == other.name

    def display_info(self) -> str:
        """
        Formats the subscription details into a single aligned table row string.

        Returns:
            str: A formatted summary containing name, monthly cost, status, category, and renewal date.
        """
        return f"{self.name:<35}| ${self.cost:<8.2f} | {self.cycle:<10} | {'Active' if self.is_active else 'Cancelled':<10} | {self.category:<18} | Next bill: {self.renewal_date}"