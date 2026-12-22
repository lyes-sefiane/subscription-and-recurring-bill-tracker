#################################################################
# Mr.Lyes SEFIANE                                               #
# ID : A00346067                                                #
# Email : lsefiane@mycambrian.ca                                #
# Program : Cybersecurity Graduate Certificate (CSEC)           #
# Institution : Cambrian College of Applied Arts and Technology #
# Course : CSC-7300 - 90268 - Fundamentals of IT - 202609 - 001 #
# Instructor : Evan POITRAS                                     #
# Subscription & Recurring Bill Tracker Main Class              #
#################################################################
import logging
from subscription_manager import SubscriptionManager
from subscription_menu import SubscriptionMenu
from logger import AppLogger

class Main:
    """Entry-point controller that initializes and launches the Subscription Tracker."""

    subscriptionManager: SubscriptionManager
    subscription_menu: SubscriptionMenu

    def __init__(self):
        """Initializes the logger, subscription data manager, and interactive menu."""
        self.logger = logging.getLogger(self.__class__.__name__)
        self.logger.info("Subscription & Recurring Bill Tracker application started")
        self.subscription_manager = SubscriptionManager("./subscription.json")
        self.subscription_menu = SubscriptionMenu(self.subscription_manager)

    def display_welcome(self):
        """Displays the startup welcome banner and loaded subscription count."""
        count = len(self.subscription_manager.get_all_subscriptions())
        print("\n=======================================================")
        print("   Welcome to Subscription & Recurring Bill Tracker    ")
        print("=======================================================")
        print(f"Loaded {count} existing subscription(s).\n")

    def run(self):
        """Starts the main interactive user menu loop."""
        self.display_welcome()
        self.logger.info("Menu started")
        self.subscription_menu.run()

if __name__ == '__main__':
    AppLogger()
    app = Main()
    app.run()


