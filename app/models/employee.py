"""
Employee SQLAlchemy ORM Model.

INTERN 1 TASK — Implement this file by following the Department model
as a reference (see app/models/department.py).

Steps:
    1. Import the necessary SQLAlchemy column types.
    2. Define the Employee class inheriting from Base.
    3. Add all required columns listed below.
    4. Define __repr__ for easy debugging.
    5. Add a ForeignKey relationship to the Department model.

Required Fields:
    - employee_id   : Integer, primary key, auto-increment
    - employee_code : String(20), unique, not nullable (e.g. "EMP001")
    - employee_name : String(150), not nullable
    - email         : String(200), unique, not nullable
    - mobile_no     : String(15), nullable
    - department_id : Integer, ForeignKey("departments.department_id"), not nullable
    - joining_date  : Date, not nullable
    - is_active     : Boolean, default=True

Hints:
    - Use `from sqlalchemy import ForeignKey` for the FK column.
    - Use `from sqlalchemy.orm import relationship` to add a back-reference
      to Department (optional but useful for joins).
    - The table name should be "employees".
    - Follow the exact same column definition style shown in department.py.

Reference: app/models/department.py
"""

# TODO: Import Base from app.database.base
# TODO: Import required SQLAlchemy types (Integer, String, Boolean, Date, ForeignKey)
# TODO: Import Mapped, mapped_column from sqlalchemy.orm

# TODO: Define the Employee class inheriting from Base
# class Employee(Base):
#     __tablename__ = "employees"
#
#     TODO: Add employee_id column (Integer, primary key, autoincrement)
#
#     TODO: Add employee_code column (String(20), unique, not nullable)
#           Example value: "EMP001"
#
#     TODO: Add employee_name column (String(150), not nullable)
#
#     TODO: Add email column (String(200), unique, not nullable)
#
#     TODO: Add mobile_no column (String(15), nullable=True)
#
#     TODO: Add department_id column as ForeignKey to departments.department_id
#           This links each employee to one department.
#
#     TODO: Add joining_date column (Date type, not nullable)
#
#     TODO: Add is_active column (Boolean, default=True)
#
#     TODO: (Optional) Add a relationship() back to Department model
#           This allows: employee.department.department_name
#
#     TODO: Define __repr__ method for debugging
#           Example: f"<Employee id={self.employee_id} code='{self.employee_code}'>"
