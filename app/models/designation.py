"""
Designation SQLAlchemy ORM Model.

INTERN 4 TASK — Implement this model for employee designations.

A Designation is a job title that belongs to a Department.
For example: "Senior Engineer" → "Engineering" department.

Steps:
    1. Import Base, required SQLAlchemy types, ForeignKey, Mapped, mapped_column.
    2. Define the Designation class with all required fields.
    3. Link designation to department via a ForeignKey.
    4. Consider adding a relationship() to Department for easy navigation.

Required Fields:
    - designation_id   : Integer, primary key, auto-increment
    - designation_name : String(100), not nullable
    - department_id    : Integer, ForeignKey("departments.department_id"), not nullable
    - description      : Text, nullable

Design Note:
    - A designation_name may repeat across departments
      (e.g., "Manager" can exist in both HR and Engineering).
    - Consider a UNIQUE constraint on (designation_name, department_id)
      to avoid duplicates within the same department.

Reference: app/models/department.py
"""

# TODO: Import Base from app.database.base
# TODO: Import required SQLAlchemy types (Integer, String, Text, ForeignKey)
# TODO: Import Mapped, mapped_column from sqlalchemy.orm
# TODO: (Optional) Import relationship from sqlalchemy.orm

# TODO: Define the Designation class inheriting from Base
# class Designation(Base):
#     __tablename__ = "designations"
#
#     TODO: Add designation_id (Integer, primary_key=True, autoincrement=True)
#
#     TODO: Add designation_name (String(100), nullable=False)
#
#     TODO: Add department_id (Integer, ForeignKey("departments.department_id"), nullable=False)
#           This links the designation to its parent department.
#
#     TODO: Add description (Text, nullable=True)
#
#     TODO: (Optional) Add __table_args__ for a composite unique constraint:
#           UniqueConstraint("designation_name", "department_id", name="uq_designation_department")
#           This prevents duplicate job titles within the same department.
#
#     TODO: (Optional) Add relationship() to Department
#           department: Mapped["Department"] = relationship("Department", back_populates="designations")
#
#     TODO: Define __repr__ method
#           Example: f"<Designation id={self.designation_id} name='{self.designation_name}'>"
