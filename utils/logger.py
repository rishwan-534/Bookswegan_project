import logging
import os


def setup_logger():
    # 1. robust path construction
    # Get the folder where THIS script (logger.py) lives: .../utils
    current_dir = os.path.dirname(os.path.abspath(__file__))

    # Go up one level to the project root: .../test_automation_framework
    project_root = os.path.dirname(current_dir)

    # define the target folder: .../reports/logs
    log_dir = os.path.join(project_root, "reports", "logs")

    # Define the final file path
    log_file = os.path.join(log_dir, "automation.log")

    # 2. Create the folder if it's missing
    if not os.path.exists(log_dir):
        os.makedirs(log_dir)

    # 3. Setup the Logger
    logger = logging.getLogger("Bookswagon_Automation")
    logger.setLevel(logging.DEBUG)

    # Prevent duplicate logs if the logger is already setup
    if not logger.handlers:
        # File Handler (Writes to the file)
        file_handler = logging.FileHandler(log_file)
        file_handler.setLevel(logging.DEBUG)

        # Console Handler (Prints to the screen)
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.INFO)

        # Formatting
        formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s', datefmt='%Y-%m-%d %H:%M:%S')
        file_handler.setFormatter(formatter)
        console_handler.setFormatter(formatter)

        logger.addHandler(file_handler)
        logger.addHandler(console_handler)

    return logger