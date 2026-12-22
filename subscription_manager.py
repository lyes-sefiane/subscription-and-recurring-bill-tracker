#################################################################
# Mr.Lyes SEFIANE                                               #
# ID : A00346067                                                #
# Email : lsefiane@mycambrian.ca                                #
# Program : Cybersecurity Graduate Certificate (CSEC)           #
# Institution : Cambrian College of Applied Arts and Technology #
# Course : CSC-7300 - 90268 - Fundamentals of IT - 202609 - 001 #
# Instructor : Evan POITRAS                                     #
# SubscriptionManager Class                                     #
#################################################################
import json
import logging

from subscription import Subscription


class SubscriptionManager:
    """Manages the collection, persistence, filtering, and cost calculations of subscriptions."""
    subscriptions: list[Subscription]
    filename:str

    def __init__(self, filename:str=""):
        """
        Initializes the SubscriptionManager and loads existing subscriptions from file.

        Args:
            filename (str): Path to the JSON storage file. Defaults to "".
        """
        self.logger = logging.getLogger(self.__class__.__name__)
        self.subscriptions = []
        self.filename = filename
        self.load_subscriptions()


    def load_subscriptions(self):
        """
        Reads subscription records from the JSON file and populates the manager.
        Handles missing files gracefully by logging the event and starting with an empty list.
        """
        try:
            with open(self.filename, 'r') as file:
                subscription_list = json.load(file)
                for current_subscription in subscription_list:
                    _subscription: Subscription = Subscription().from_dict(current_subscription)
                    self.add_new_subscription(_subscription)
            self.logger.info(f"Successfully loaded {self.subscriptions.__len__()} subscription(s) from {self.filename} file. Operations complete.")
        except FileNotFoundError:
            self.logger.error(f"Could not find {self.filename} file.", exc_info=True)
            print(f"File {self.filename} not found.\n")
        except json.decoder.JSONDecodeError:
            self.logger.error(f"Could not parse {self.filename} (corrupted or invalid JSON). Starting fresh.", exc_info=True)
            print(f"Could not parse {self.filename} (corrupted or invalid JSON). Starting fresh.\n")

    def add_new_subscription(self, subscription:Subscription):
        """
        Appends a new Subscription object to the internal list and logs the action.

        Args:
            subscription (Subscription): The subscription instance to add.
        """
        self.subscriptions.append(subscription)
        self.logger.info(f"Adding new subscription: {subscription.display_info()}.")

    def update_subscription(self, index:int, cost: float, renewal_date: str):
        """Updates an existing subscription's cost and renewal date, and marks it as active.

        Args:
            index (int): The 1-based index of the subscription to update.
            cost (float): The new billing cost for the subscription.
            renewal_date (str): The new renewal date (YYYY-MM-DD).
        """
        _subscription: Subscription = self.get_subscriptions_at(index - 1)
        _subscription.cost = cost
        _subscription.renewal_date = renewal_date
        _subscription.is_active = True
        self.logger.info(f"Updated subscription: {_subscription.display_info()}")

    def get_all_subscriptions(self) -> list[Subscription]:
        """
        Retrieves the complete list of managed subscriptions.

        Returns:
            list[Subscription]: All stored Subscription instances.
        """
        self.logger.info(f"Getting all subscriptions.")
        return self.subscriptions

    def get_subscriptions_at(self, index:int) -> Subscription:
        """
        Retrieves a single subscription by its zero-based list index.

        Args:
            index (int): The position of the subscription in the list.

        Returns:
            Subscription: The Subscription instance at the specified index.
        """
        self.logger.info(f"Getting subscription at index: {index}.")
        return self.subscriptions[index]

    def filter_subscriptions_by_category(self, category:str) -> list[Subscription]:
        """
        Filters subscriptions matching a given category.

        Args:
            category (str): The category name to filter by.

        Returns:
            list[Subscription]: Subscriptions belonging to the specified category.
        """
        self.logger.info(f"Filtering subscriptions by category: {category}.")
        return [_subscription for _subscription in self.get_all_subscriptions() if _subscription.category.lower() == category.strip().lower()]

    def filter_subscriptions_by_status(self, is_active:bool) -> list[Subscription]:
        """
        Filters subscriptions based on their active or cancelled status.

        Args:
            is_active (bool): True to retrieve active subscriptions, False for cancelled ones.

        Returns:
            list[Subscription]: Subscriptions matching the requested active status.
        """
        self.logger.info(f"Filtering subscriptions by status: is_active = {is_active}.")
        return [_subscription for _subscription in self.get_all_subscriptions() if _subscription.is_active == is_active]

    def calculate_totals(self) -> tuple[float, float]:
        """
        Calculates total normalized monthly and annual spending across all active subscriptions.

        Returns:
            tuple[float, float]: A tuple containing (total_monthly_cost, total_annual_cost).
        """
        monthly_costs = 0.0
        annually_costs:float = 0.0
        _active_subscriptions: list[Subscription] = self.filter_subscriptions_by_status(is_active=True)
        for _active_subscription in _active_subscriptions:
            monthly_costs += _active_subscription.get_monthly_cost()
            annually_costs += _active_subscription.get_annual_cost()
        self.logger.info(f"Calculated totals: Monthly: ${monthly_costs:.2f}, Annual: ${annually_costs:.2f} costs.")
        return monthly_costs, annually_costs

    def save_subscriptions(self):
        """Flatten all subscriptions and export their data to a JSON file."""
        subscription_dict = [ _subscription.to_dict() for _subscription in self.subscriptions ]
        try:
            with open(self.filename, 'w') as file:
                json.dump(subscription_dict, file, indent=4, sort_keys=False)
            self.logger.info(f"Exporting {self.subscriptions.__len__()} subscriptions to {self.filename}.")
        except OSError as e:
            self.logger.error(f"Error while saving subscriptions to {self.filename}: {e}", exc_info=True)
            print(f"Error while saving subscriptions to {self.filename}.")

    def cancel_subscription(self, subscription:Subscription):
        """
        Marks an existing subscription as cancelled (inactive).

        Args:
            subscription (Subscription): The subscription instance to cancel.

        Raises:
            ValueError: If the provided subscription does not exist in the manager.
        """
        if subscription not in self.subscriptions:
            raise ValueError("Subscription not found in manager.")
        subscription.cancel()
        self.logger.info(f"Cancelled subscription: {subscription.display_info()}.")

    def display_subscriptions(self, subscriptions: list[Subscription] | None = None) -> None:
        """
        Prints a numbered, formatted list of subscriptions to the console.

        Args:
            subscriptions (list[Subscription] | None): Optional subset of subscriptions to display.
                Defaults to all managed subscriptions if None.
        """
        if subscriptions is None:
            subscriptions = self.subscriptions
        self.logger.info(f"Displaying {len(subscriptions)} subscription(s).")
        for _id, _subscription in enumerate(subscriptions, start=1):
            print(f"{_id}. {_subscription.display_info()}")