import logging

logger = logging.getLogger("employee_app")

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)

logger.info("Employee application started")

logger.warning("Employee details are incomplete")

logger.error("Employee record not found")