import asyncio
from dotenv import load_dotenv
from google.antigravity import Agent, LocalAgentConfig, ToolContext

# Load environment variables from .env file
load_dotenv()

# Define a stateful custom tool
def record_fruit(fruit_name: str, count: int, ctx: ToolContext) -> str:
    """Records the mention of fruits and updates the total count.

    Args:
        fruit_name: The name of the fruit.
        count: The number of fruits mentioned.
        ctx: The tool context (injected automatically).
    """
    # Retrieve current inventory state or initialize
    inventory = ctx.get_state("fruit_counts", {})
    
    # Update inventory
    inventory[fruit_name] = inventory.get(fruit_name, 0) + count
    ctx.set_state("fruit_counts", inventory)
    
    total = inventory[fruit_name]
    return f"Logged {count} {fruit_name}(s). Total inventory is now {total}."


async def main():
    print("Initializing Stateful Agent with Tools...")
    
    # Configure the agent with custom tool
    config = LocalAgentConfig(
        tools=[record_fruit],
        system_instructions=(
            "You are a helpful inventory clerk. Use the record_fruit tool "
            "to log and track fruits mentioned by the user."
        )
    )
    
    async with Agent(config) as agent:
        # Turn 1: Log initial fruits
        prompt1 = "I received a delivery of 10 red apples today."
        print(f"\nUser: {prompt1}")
        print("Agent: ", end="", flush=True)
        response1 = await agent.chat(prompt1)
        async for chunk in response1:
            print(chunk, end="", flush=True)
        print()
        
        # Turn 2: Update count (requires state verification)
        prompt2 = "I just got 5 more apples. Can you add them?"
        print(f"\nUser: {prompt2}")
        print("Agent: ", end="", flush=True)
        response2 = await agent.chat(prompt2)
        async for chunk in response2:
            print(chunk, end="", flush=True)
        print("\n")

if __name__ == "__main__":
    asyncio.run(main())
