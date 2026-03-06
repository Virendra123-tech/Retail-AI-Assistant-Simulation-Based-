from retail_agent import run_agent

# test shopping
print(run_agent("I need a gown under 300 in size 8 on sale"))

print("\n-----------------\n")

# test return
print(run_agent("Order O0001 can I return it?"))