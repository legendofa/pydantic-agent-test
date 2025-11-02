import os
from pydantic_ai import Agent
from pydantic_ai.providers.openai import OpenAIProvider
from pydantic_ai.models.openai import OpenAIChatModel
from agent.tools import FilterByBrand, FilterByPrice, FilterBySeason, SearchByImage
from database import SimpleVectorDB
from agent.image_generator import ImageGenerator

class FashionAgent:
    def __init__(self, db: SimpleVectorDB):
        self.db = db
        provider = OpenAIProvider(api_key=os.getenv("OPENAI_API_KEY"))
        model = OpenAIChatModel("gpt-4o", provider=provider)
        self.llm = Agent(
            model=model,
            tools=[FilterByBrand, FilterByPrice, FilterBySeason, SearchByImage],
        )
        self.image_generator = ImageGenerator()

    async def _execute_tool(self, tool_call):
        tool_name = tool_call.tool_name
        tool_args = tool_call.parameters

        filtered_items = []
        if tool_name == "FilterByBrand":
            brand = tool_args['brand'].lower()
            filtered_items = [item for item in self.db.metadata if item.get('brand', '').lower() == brand]
            return filtered_items
        elif tool_name == "FilterByPrice":
            min_price = tool_args['min_price']
            max_price = tool_args['max_price']
            filtered_items = [item for item in self.db.metadata if min_price <= item.get('price', 0) <= max_price]
            return filtered_items
        elif tool_name == "FilterBySeason":
            season = tool_args['season'].lower()
            filtered_items = [item for item in self.db.metadata if item.get('season', '').lower() == season]
            return filtered_items
        elif tool_name == "SearchByImage":
            print(f"Executing SearchByImage with args: {tool_args} (Not yet implemented)")
            return []
        else:
            print(f"Unknown tool: {tool_name}")
            return []

    async def run(self, query: str):
        # Run the agent to get tools to use
        response = await self.llm.run(f"Query: {query}")

        outfit_items = []
        # Assuming response object has a way to access tool calls
        # This part needs to be adapted based on actual pydantic-ai Agent response structure
        if hasattr(response, 'tool_calls') and response.tool_calls:
            for tool_call in response.tool_calls:
                result = await self._execute_tool(tool_call)
                outfit_items.extend(result)
        else:
            # If no tool calls, just use the raw response as an item
            outfit_items.append({'description': str(response)})

        # Outfit composition logic
        composed_outfit = {}
        categories = ["top", "bottom", "shoes", "accessory"]
        for category in categories:
            for item in outfit_items:
                if item.get('category', '').lower() == category:
                    composed_outfit[category] = item
                    break
        
        outfit = []
        for category in categories:
            if category in composed_outfit:
                outfit.append(composed_outfit[category])
            else:
                outfit.append(f"Missing {category}")

        # Generate outfit image
        image_path = self.image_generator.generate_outfit_image(outfit)

        return outfit, image_path
