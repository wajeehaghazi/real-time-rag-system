from services.openai_client import client_openai


def generate_streaming_response(prompt):

    response = client_openai.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        stream=True
    )

    for chunk in response:

        content = chunk.choices[0].delta.content

        if content:
            yield content