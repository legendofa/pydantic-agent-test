## FEATURE:

- Pydantic AI agent which does fashion recommendations for a user.
- The fashion agent tries to compose a full outfit according to the available items in the fashion item database and the users constrains.
- The fashion item database consists of fashion items embedded a vector database (FAISS), the agent uses tools that can retrieve items and metadata to satisfy the constrains that the user has set.
- The agent retrieves a full outfit of fashion items, tries to work out a configuration which satisfies all constrains and then presents the user the result.
    - Constrains can be filtered programmatically and combined through iterative reasoning.
    - The user than can give suggestions, further constrains via the chat interface to further guide the agent in right direction, to compose the outfit that the user wants.
- When the agent returns the finished output the program also generates an image of the complete outfit using all the input images as a preview for the user
    - It uses Google Gemini 2.5 Flash Image (NanoBanana) via Python Google GenAI SDK.
- The agent should have tools to programmatically filter items in the database, through constrains
    - For example: Net Price, Brand Name, Season
- The agent should use mem0, for an additional memory component enhance the agents memory capabilities

- We already embedded the items with FashionCLIP into a FAISS vector DB instance, the interface is defined in `examples/fashion_database_definition.py` and the load process in `examples/load_database_definition.py`.

## EXAMPLES:

In the `examples/` folder, there is a README for you to read to understand what the example is all about and also how to structure your own README when you create documentation for the above feature.

- `examples/fashion_database_definition.py` - Explains the `SimpleVectorDB` class which includes fashion items with metadata.
- `examples/load_database_definition.py` - Defines the interface with which the existing vector database can be loaded
- `examples/METADATA_EXAMPLE.md` an example of fields available through the metadata queries.

Don't copy any of these examples directly, it is for a different project entirely. But use this as inspiration and for best practices.

## DOCUMENTATION:

Documentation of  Pydantic AI, Python Google GenAI SDK and Mem0 can be queried under: `rag_search_knowledge_base(query="vector functions", source_id="src_abc123"`

## OTHER CONSIDERATIONS:

- Include a .env.example, README with instructions for setup and run the agent
- Include the project structure in the README.
- Virtual environment has already been set up with the necessary dependencies.
- Use python_dotenv and load_env() for environment variables
