from dotenv import load_dotenv
from langchain_groq import ChatGroq
import os

load_dotenv()

Q = 3

if Q == 2:
    print("Groq Key Loaded:", bool(os.getenv("GROQ_API_KEY")))
    print("Mistral Key Loaded:", bool(os.getenv("MISTRAL_API_KEY")))

elif Q == 3:
    llm = ChatGroq(model="llama-3.1-8b-instant", temperature=0)
    response = llm.invoke("Explain AI in exactly 3 short lines.")
    print(response.content)

elif Q == 4:
    llm = ChatGroq(
        model="llama-3.1-8b-instant",
        temperature=0.2,
        max_tokens=50
    )

    response = llm.invoke("Introduce yourself in 3 sentences.")
    print("Q4 Response:")
    print(response.content)

    print("\nObservation:")
    print("Temperature controls creativity, while max_tokens limits response length.")

elif Q == 5:
    from langchain_mistralai import ChatMistralAI

    llm = ChatMistralAI(model="mistral-small-2603")

    response = llm.invoke(
        "Explain Artificial Intelligence in simple words with one example and one key idea."
    )

    print(response.content)

elif Q == 6:
    from langchain_groq import ChatGroq
    from langchain_mistralai import ChatMistralAI

    q = "What are the advantages of LangChain? Answer in 2 short lines."

    groq = ChatGroq(model="llama-3.1-8b-instant", temperature=0)
    mistral = ChatMistralAI(model="mistral-small-2603")

    print("Groq Response:\n", groq.invoke(q).content)
    print("\nMistral Response:\n", mistral.invoke(q).content)

elif Q == 7:
    from langchain_groq import ChatGroq

    prompt = "Write a short creative story about a robot cooking dinner."

    for temp in [0.1, 0.7, 1.2]:
        llm = ChatGroq(
            model="llama-3.1-8b-instant",
            temperature=temp,
            max_tokens=50
        )
        print(f"\nTemperature {temp}:")
        print(llm.invoke(prompt).content)

elif Q == 8:
    from langchain_groq import ChatGroq

    llm = ChatGroq(
        model="llama-3.1-8b-instant",
        temperature=0.2,
        max_tokens=40
    )

    print("Chatbot: Type 'exit' to stop.")

    while True:
        user = input("You: ")
        if user.lower() == "exit":
            print("Bot: Goodbye!")
            break

        prompt = f"Answer in ONE short sentence (maximum 10 words): {user}"
        print("Bot:", llm.invoke(prompt).content)

elif Q == 9:
    from langchain_groq import ChatGroq

    llm = ChatGroq(model="llama-3.1-8b-instant", temperature=0.2)

    prompt = """Explain Artificial Intelligence.
Give:
Definition: 1 short line
Example: 1 short line
Key Idea: 1 short line"""

    print(llm.invoke(prompt).content)

#Q10 MINI PROJECT :-
elif Q == 10:
    from langchain_groq import ChatGroq
    from langchain_mistralai import ChatMistralAI

    choice = input("Choose model (groq/mistral): ").lower()

    try:
        if choice == "groq":
            llm = ChatGroq(
                model="llama-3.1-8b-instant",
                temperature=0.2,
                max_tokens=80
            )
        elif choice == "mistral":
            llm = ChatMistralAI(
                model="mistral-small-2603",
                max_tokens=80
            )
        else:
            print("Invalid model choice.")
            exit()

        print("\nMulti-Model Assistant Started")
        print("Model:", choice.upper())
        print("Type 'quit' to exit.\n")

        while True:
            question = input("You: ")

            if question.lower() == "quit":
                print("Assistant: Goodbye!")
                break

            prompt = f"Answer in 3 short lines: {question}"
            response = llm.invoke(prompt)

            print("Assistant:")
            print(response.content)
            print()

    except Exception:
        print("Error: API key missing or model failed.")