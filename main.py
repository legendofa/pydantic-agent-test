import asyncio
from dotenv import load_dotenv

load_dotenv()

from database import load_vdb
from agent.fashion_agent import FashionAgent

async def main():
    fashion_db = load_vdb("fashion_clip")
    agent = FashionAgent(db=fashion_db)

    while True:
        query = await asyncio.to_thread(input, "You: ")
        if query.lower() == "exit":
            break
        outfit, image_path = await agent.run(query)
        print(f"Agent: Here is your outfit: {outfit}")
        print(f"Agent: You can view the outfit image at: {image_path}")

if __name__ == "__main__":
    asyncio.run(main())
