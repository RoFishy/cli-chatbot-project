import json
from openai import OpenAI

def load_client(key):
    client = OpenAI(api_key=key)
    return client

def load_personalities(path):
    loaded_personalities = {}

    with open(path, "r") as f:
        loaded_personalities = json.load(f)

    print("-----------[AI PERSONALITIES]-----------\n")
    for personality in loaded_personalities:
        print(f"{personality}: {loaded_personalities[personality]["Description"] or "N/A"}")
    print("\n")

    return loaded_personalities

def select_personality(personalities):
    personality_input = input("Select a personality for your ChatBot responses (case sensitive): ")

    if personalities[personality_input]:
        print(f"Setting up your chat with {personality_input}...")
        return personality_input
    else:
        print("Invalid personality passed -- program terminating.")
        return False
    
def get_personality_prompt(personalities, name):
    if personalities[name]:
        return personalities[name]["Prompt"]
    else:
        return False