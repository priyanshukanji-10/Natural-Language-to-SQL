from sqlalchemy import inspect
from database.connection import engine


def get_database_schema():

    inspector = inspect(engine)

    schema_info = ""

    # Get all tables
    tables = inspector.get_table_names(schema="public")

    for table in tables:

        schema_info += f"\nTABLE: {table}\n"

        # Get columns
        columns = inspector.get_columns(table, schema="public")

        for column in columns:

            column_name = column["name"]
            column_type = column["type"]
            nullable = column["nullable"]

            schema_info += (
                f"  COLUMN: {column_name}, "
                f"TYPE: {column_type}, "
                f"NULLABLE: {nullable}\n"
            )

        # Get primary keys
        primary_keys = inspector.get_pk_constraint(table, schema="public")

        schema_info += f"  PRIMARY KEY: " f"{primary_keys['constrained_columns']}\n"

        # Get foreign keys
        foreign_keys = inspector.get_foreign_keys(table, schema="public")

        for fk in foreign_keys:

            schema_info += (
                f"  FOREIGN KEY: "
                f"{fk['constrained_columns']} "
                f"REFERENCES "
                f"{fk['referred_table']} "
                f"{fk['referred_columns']}\n"
            )

    return schema_info


if __name__ == "__main__":

    schema = get_database_schema()

    print("DATABASE SCHEMA")
    print("====================")
    print(schema)
