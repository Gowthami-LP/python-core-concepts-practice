from fastapi import FastAPI, HTTPException

from app.logger_config import logger

app = FastAPI()
employees = {}


@app.get("/employees/{employee_id}")
def get_employee(employee_id: int):
    try:
        employee = employees[employee_id]
        logger.info("Employee found: %s", employee_id)
        return employee
    except KeyError:
        logger.warning("Employee not found: %s", employee_id)
        raise HTTPException(
            status_code=404,
            detail="Employee not found",
        )


@app.post("/employees")
def create_employee(employee_id: int, name: str, age: int):
    logger.info("Employee registration requested: %s", employee_id)

    if employee_id in employees:
        logger.warning("Duplicate employee ID: %s", employee_id)
        raise HTTPException(
            status_code=409,
            detail="Employee already exists",
        )

    employees[employee_id] = {
        "name": name,
        "age": age,
    }
    logger.info("Employee created successfully: %s", employee_id)
    return {
        "message": "Employee created successfully",
        "employee_id": employee_id,
    }