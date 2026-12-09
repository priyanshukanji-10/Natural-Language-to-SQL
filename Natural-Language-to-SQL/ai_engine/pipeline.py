from ai_engine.sql_generator import generate_sql
from database.db_manager import execute_query


def process_question(question):

    if not question or not question.strip():
        raise ValueError("Please enter a valid question.")

    # Step 1: Generate SQL using Ollama
    sql = generate_sql(question)

    if not sql:
        raise ValueError("SQL generation failed.")

    print("\nGenerated SQL:")
    print("-" * 50)
    print(sql)

    # Step 2: Execute SQL on PostgreSQL
    result = execute_query(sql)

    # Step 3: Return SQL and database results
    return {
        "question": question,
        "sql": sql,
        "columns": result["columns"],
        "rows": result["rows"],
        "row_count": result["row_count"],
    }


def display_results(result):

    print("\nQuery Results:")
    print("-" * 70)

    columns = result["columns"]
    rows = result["rows"]

    if not columns:
        print("No result columns returned.")
        return

    print(" | ".join(columns))
    print("-" * 70)

    if not rows:
        print("No records found.")
    else:
        for row in rows:
            print(" | ".join(str(value) for value in row))

    print("-" * 70)
    print("Total records:", result["row_count"])


if __name__ == "__main__":

    print("=" * 60)
    print("NATURAL LANGUAGE TO SQL SYSTEM")
    print("=" * 60)

    question = input("\nEnter your question: ")

    try:
        result = process_question(question)
        display_results(result)

    except Exception as error:
        print("\nError:", error)
