from logger_config import logger


# Employee registration function
def register_employee(name, age, salary):

    logger.info("Employee registration started")

    try:

        # Validate employee name
        if not name:
            raise ValueError("Employee name cannot be empty")

        # Validate employee age
        if age < 18:
            raise ValueError("Employee must be at least 18 years old")

        # Validate salary
        if salary <= 0:
            raise ValueError("Salary must be greater than zero")

        # Employee registration successful
        logger.info(
            "Employee registered successfully: %s",
            name
        )

        return {
            "name": name,
            "age": age,
            "salary": salary
        }

    except ValueError:

        logger.exception("Employee registration failed")

        return None


# Main program
if __name__ == "__main__":

    logger.info("Application started")

    employee = register_employee(
        name="John",
        age=15,
        salary=30000
    )

    if employee:
        print("Employee registered:", employee)

    logger.info("Application completed")