from ai_engine.llm import generate_response

from ai_engine.prompt import get_system_prompt, build_user_prompt

from database.schema import get_database_schema


def clean_sql(response):

    if not response:
        return None

    response = response.strip()

    # Remove Markdown code fences if generated
    if response.startswith("```"):
        lines = response.splitlines()

        if lines[-1].strip() == "```":
            lines = lines[:-1]

        lines = lines[1:]
        response = "\n".join(lines)

    return response.strip()


def generate_sql(question):

    # Get actual database schema
    schema = get_database_schema()

    # Build prompts
    system_prompt = get_system_prompt()

    user_prompt = build_user_prompt(question, schema)

    # Ask LLM to generate SQL
    response = generate_response(system_prompt, user_prompt)

    # Clean response
    sql_query = clean_sql(response)

    return sql_query


if __name__ == "__main__":

    question = input("Enter your question: ")

    sql = generate_sql(question)

    print("\nGenerated SQL:")
    print("-------------------------")
    print(sql)
