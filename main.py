import os
from dotenv import load_dotenv
from util import *

load_dotenv()

if __name__ == "__main__":
    client = load_client(os.getenv("API_KEY"))
    loaded_personalities = load_personalities("personalities.json")

    chosen_personality = select_personality(loaded_personalities)

    def get_response(input):
        instruction = get_personality_prompt(loaded_personalities, chosen_personality)
        if instruction:
            try:
                response = client.responses.create(
                    model="gpt-4o-mini",
                    instructions=instruction,
                    input=input,
                )
                return response.output_text
            except Exception as e:
                print(e)
                return False
        else:
            return False

    def start_session():
        print("Your session has started.\n")
        while True:
            question = input("Type your message: ")

            response = get_response(question)
            if response:
                print(f"{chosen_personality}: {response}")
            else:
                print("An error occurred. Session terminated")
                break

    if chosen_personality:
        start_session()