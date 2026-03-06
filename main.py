from agent.retail_agent import run_agent

print("Retail AI Assistant")
print("Type 'exit' to quit")

while True:

    user_input = input("\nUser: ")

    if user_input.lower() == "exit":
        break

    response = run_agent(user_input)

    print("\nAssistant:", response)