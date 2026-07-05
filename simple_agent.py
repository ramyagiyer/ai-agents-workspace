import asyncio
from dotenv import load_dotenv
from google.antigravity import Agent, LocalAgentConfig

# Load environment variables from .env file
load_dotenv()

async def main():
    print("Initializing Simple Agent...")
    
    # Configure the agent (uses the default gemini-3.5-flash model)
    config = LocalAgentConfig(
        system_instructions="You are a helpful and concise coding assistant."
    )
    
    async with Agent(config) as agent:
        prompt = "Explain in one sentence what a neural network is."
        print(f"\nUser: {prompt}")
        print("Agent: ", end="", flush=True)
        
        # Start the chat conversation
        response = await agent.chat(prompt)
        
        # Stream response chunks as they arrive
        async for chunk in response:
            print(chunk, end="", flush=True)
        print("\n")

if __name__ == "__main__":
    asyncio.run(main())
