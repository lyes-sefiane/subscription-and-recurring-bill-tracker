#################################################################
# Mr.Lyes SEFIANE                                               #
# ID : A00346067                                                #
# Email : lsefiane@mycambrian.ca                                #
# Program : Cybersecurity Graduate Certificate (CSEC)           #
# Institution : Cambrian College of Applied Arts and Technology #
# Course : CSC-7300 - 90268 - Fundamentals of IT - 202609 - 001 #
# Instructor : Evan POITRAS                                     #
# SubscriptionMenu Class                                        #
#################################################################
import logging
from dataclasses import field
from typing import Callable

from input_validator import InputValidator
from subscription import Subscription
from subscription_manager import SubscriptionManager

class SubscriptionMenu:
    """Manages the command-line interface (CLI) for the Subscription Tracker.

    Displays menu options, captures and validates user input, and delegates
    subscription operations to the SubscriptionManager.

    Attributes:
        input_validator (InputValidator): Validates user inputs (choices, costs, dates).
        subscription_manager (SubscriptionManager): Handles core subscription data and logic.
        options (dict[str, tuple[str, Callable[[], None]]]): Maps menu keys to labels and handlers.
        is_running (bool): Controls the main application loop state.
    """

    input_validator:InputValidator
    subscription_manager: SubscriptionManager
    options: dict[str, tuple[str, Callable[[], None]]] = field(init=False)
    is_running: bool

    def __init__(self, subscription_manager:SubscriptionManager):
        """Initializes the SubscriptionMenu with a SubscriptionManager instance.

        Args:
            subscription_manager (SubscriptionManager): The manager responsible for
                storing and manipulating subscription records.
        """
        self.logger = logging.getLogger(self.__class__.__name__)
        self.subscription_manager = subscription_manager
        self.is_running = False
        self.options = {
            "1" : ("Add a New Subscription", self.handle_new_subscription),
            "2" : ("View All Subscriptions", self.handle_display_subscriptions),
            "3" : ("View Spending Summary (Monthly & Annually)", self.handle_spending_subscriptions),
            "4" : ("Filter Subscription by Category", self.handle_find_subscription),
            "5" : ("Update Subscription", self.handle_update_subscription),
            "6" : ("Cancel Subscription", self.handle_cancel_subscription),
            "7" : ("Save & Exit", self.handle_save_and_exit)
        }
        self.input_validator = InputValidator(self.options)

    def run(self):
        """Starts the main menu loop and dispatches selected user actions."""
        self.is_running = True
        while self.is_running:
            self.display_menu()
            choice = self.input_validator.get_valid_choice()
            self.logger.info(f"Option choice: {choice}")
            _,action = self.options[choice]
            action()

    def display_menu(self) -> None:
        """Prints the formatted main menu options to the console."""
        print("\n=== Subscription & Recurring Bill Tracker ===")
        for key, (label, _) in self.options.items():
            print(f"[{key}] {label}")

    def handle_new_subscription(self):
        """Prompts the user for subscription details, creates a record, and saves it."""
        print("\n=== New Subscription ===")
        _name: str = input("Name: ").strip()
        _cost: float = self.input_validator.get_valid_cost()
        _cycle: str = self.input_validator.get_valid_cycle()
        _renewal_date: str = self.input_validator.get_valid_date()
        _category: str = input("Category: ").strip()
        subscription: Subscription = Subscription(_name, _cost, _cycle, _renewal_date, _category)
        self.logger.info(f"Subscription created: {subscription.display_info()}")
        self.subscription_manager.add_new_subscription(subscription)

    def handle_display_subscriptions(self):
        """Displays all tracked subscriptions."""
        print("\n=== Display Subscriptions ===")
        self.subscription_manager.display_subscriptions()

    def handle_spending_subscriptions(self):
        """Calculates and prints the total monthly and annual subscription costs."""
        print(f"\n=== Spending Summary (Monthly & Annually)")
        costs: tuple[float, float] = self.subscription_manager.calculate_totals()
        print(f"Monthly Cost: ${costs[0]:.2f}, Annual Cost: ${costs[1]:.2f}")

    def handle_find_subscription(self):
        """Prompts for a category name and displays all matching subscriptions."""
        print("\n=== Find Subscription ===")
        _category: str = input("Please enter a category to filter subscriptions: ").strip()
        _subscriptions: list[Subscription] = self.subscription_manager.filter_subscriptions_by_category(_category)
        if len(_subscriptions) == 0:
            print(f"No subscriptions found with {_category} as category")
        self.subscription_manager.display_subscriptions(_subscriptions)

    def handle_update_subscription(self):
        """Allows the user to select an existing subscription and update its cost, renewal date, and active status."""
        print("\n=== Update Subscription ===")
        self.subscription_manager.display_subscriptions()
        try:
            _idx = int(input("Enter a subscription number to update or 0 to back to main menu: "))
            if _idx == 0:
                self.logger.info(f"Entered 0, back to main menu.")
                return
            if _idx < 1 or _idx > self.subscription_manager.subscriptions.__len__():
                raise ValueError(f"Error: Invalid choice. Subscription number to update: {_idx}")
            _cost: float = self.input_validator.get_valid_cost()
            _renewal_date: str = self.input_validator.get_valid_date()
            self.subscription_manager.update_subscription(_idx, _cost, _renewal_date)
        except ValueError as e:
            print(f"{e}")
            self.logger.error(f"Error value. {e}")
            self.handle_update_subscription()

    def handle_cancel_subscription(self):
        """Displays subscriptions and marks the user's selected subscription as cancelled."""
        print("\n=== Cancel Subscription ===")
        self.subscription_manager.display_subscriptions()
        try:
            _idx = int(input("Enter a subscription number to cancel or 0 to back to main menu: "))
            if _idx == 0:
                self.logger.info(f"Entered 0, back to main menu.")
                return
            if _idx < 1 or _idx > self.subscription_manager.subscriptions.__len__():
                raise ValueError(f"Error: Invalid choice. Subscription number to cancel: {_idx}")
            _subscription: Subscription = self.subscription_manager.get_subscriptions_at(_idx - 1)
            self.subscription_manager.cancel_subscription(_subscription)
        except ValueError as e:
            print(f"{e}")
            self.logger.error(f"Error value. {e}")
            self.handle_cancel_subscription()

    def handle_save_and_exit(self):
        """Saves all subscription data to storage and terminates the menu loop."""
        self.subscription_manager.save_subscriptions()
        self.is_running = False
        print("Goodbye!")
        self.logger.info("Exiting the application. Goodbye!")
