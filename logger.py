#################################################################
# Mr.Lyes SEFIANE                                               #
# ID : A00346067                                                #
# Email : lsefiane@mycambrian.ca                                #
# Program : Cybersecurity Graduate Certificate (CSEC)           #
# Institution : Cambrian College of Applied Arts and Technology #
# Course : CSC-7300 - 90268 - Fundamentals of IT - 202609 - 001 #
# Instructor : Evan POITRAS                                     #
# Application Logging Class                                     #
# Ref.: https://docs.python.org/3/library/logging.html          #
#################################################################
import logging

class AppLogger:
    """Configures centralized file-based logging for the application."""
    def __init__(self, log_file: str = "subscription_and_recurring_bill_tracker.log"):
        """
        Initializes the root logger to record DEBUG and higher-level events to a file.
        Overrides any existing root logger handlers to ensure consistent formatting.

        Args:
            log_file (str): Destination path for the log file. Defaults to
                'subscription_and_recurring_bill_tracker.log'.
        """
        logging.basicConfig(
            level=logging.DEBUG,
            format="%(asctime)s | %(levelname)-8s | %(name)-20s | %(message)s",
            handlers=[logging.FileHandler(log_file)],
            force=True
        )
