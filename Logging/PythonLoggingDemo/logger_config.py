import logging
import os

# Create logs folder if it does not exist
os.makedirs("logs", exist_ok=True)

# Configure logging
logging.basicConfig(
    filename="logs/application.log",

    level=logging.DEBUG,

    format=(
        "%(asctime)s - "
        "%(name)s - "
        "%(levelname)s - "
        "%(message)s"
    ),

    datefmt="%Y-%m-%d %H:%M:%S"
)

# Create a named logger
logger = logging.getLogger("employee_app")