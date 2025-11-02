# Implementation Plan: Pydantic AI Fashion Agent

## Overview
This document outlines the plan to create a Pydantic AI-powered fashion recommendation agent. The agent will compose a full outfit based on user constraints and a vector database of fashion items. It will also generate an image of the final outfit.

## Requirements Summary
- Build a Pydantic AI agent for fashion recommendations.
- The agent must compose a full outfit from a FAISS vector database.
- Users can apply constraints like price, brand, and season.
- The agent should support iterative refinement through a chat interface.
- Generate an image of the composed outfit using Google Gemini 2.5 Flash Image.
- Use `mem0` for the agent's memory.
- Provide tools for the agent to filter the fashion item database.
- Create a `README.md` and `.env.example` for setup and usage instructions.

## Research Findings
### Best Practices
- Use Pydantic models to define the structure of the agent's tools and responses.
- Separate the agent's core logic from the user interface.
- Use a tool-based approach for the agent to interact with the database.
- Implement robust error handling for database queries and image generation.

### Reference Implementations
- `examples/fashion_database_definition.py`: Provides the `SimpleVectorDB` class for the fashion item database.
- `examples/load_database_definition.py`: Shows how to load the vector database.
- `examples/METADATA_EXAMPLE.md`: An example of fields available through the metadata queries.

### Technology Decisions
- **AI Framework:** Pydantic AI for its ability to use Pydantic models for structured input and output.
- **Vector Database:** FAISS with FashionCLIP embeddings, as specified in the requirements.
- **Image Generation:** Google Gemini 2.5 Flash Image via the Python Google GenAI SDK.
- **Memory:** `mem0` to enhance the agent's memory.
- **Environment Management:** `python-dotenv` for managing environment variables.

## Implementation Tasks

### Phase 1: Foundation
1. **Task: Set up project structure**
   - Description: Create the main application file (`main.py`) and a directory for agent-related code (`agent/`).
   - Files to create: `main.py`, `agent/__init__.py`
   - Dependencies: None
   - Estimated effort: 1 hour

2. **Task: Implement environment variable handling**
   - Description: Set up `python-dotenv` to load environment variables from a `.env` file. Create a `.env.example` file.
   - Files to create: `.env`, `.env.example`
   - Files to modify: `main.py`
   - Dependencies: None
   - Estimated effort: 0.5 hours

3. **Task: Integrate vector database**
   - Description: Adapt the code from `examples/load_database_definition.py` to load the FAISS vector database in the main application.
   - Files to modify: `main.py`
   - Dependencies: Task 1
   - Estimated effort: 1.5 hours

### Phase 2: Core Implementation
1. **Task: Define agent tools**
   - Description: Create Pydantic models for the tools the agent will use to query the vector database (e.g., `FilterByBrand`, `FilterByPrice`).
   - Files to create: `agent/tools.py`
   - Dependencies: Task 1
   - Estimated effort: 2 hours

2. **Task: Implement agent**
   - Description: Create the Pydantic AI agent, equipping it with the defined tools and integrating `mem0` for memory.
   - Files to create: `agent/fashion_agent.py`
   - Files to modify: `main.py`
   - Dependencies: Task 4
   - Estimated effort: 3 hours

### Phase 3: Integration & Testing
1. **Task: Implement outfit composition logic**
   - Description: Develop the logic for the agent to select a full outfit (e.g., top, bottom, shoes) that satisfies all user constraints.
   - Files to modify: `agent/fashion_agent.py`
   - Dependencies: Task 5
   - Estimated effort: 3 hours

2. **Task: Implement image generation**
   - Description: Integrate the Google Gemini 2.5 Flash Image generation to create a preview of the outfit.
   - Files to create: `agent/image_generator.py`
   - Files to modify: `agent/fashion_agent.py`
   - Dependencies: Task 6
   - Estimated effort: 2 hours

3. **Task: Create CLI**
   - Description: Build a simple command-line interface for users to interact with the fashion agent.
   - Files to modify: `main.py`
   - Dependencies: Task 5
   - Estimated effort: 1.5 hours

### Phase 4: Documentation
1. **Task: Write README.md**
   - Description: Create a comprehensive `README.md` with instructions on setup, project structure, and how to run the agent.
   - Files to create: `README.md`
   - Dependencies: None
   - Estimated effort: 2 hours

## Codebase Integration Points
### Files to Modify
- `main.py`: Main application entry point, will orchestrate the agent and UI.

### New Files to Create
- `main.py`: Main application file.
- `agent/__init__.py`: Package indicator for the `agent` module.
- `agent/tools.py`: Defines the tools for the agent.
- `agent/fashion_agent.py`: Implements the core fashion agent logic.
- `agent/image_generator.py`: Handles the outfit image generation.
- `README.md`: Project documentation.
- `.env`: For environment variables.
- `.env.example`: Example environment file.

### Existing Patterns to Follow
- The `SimpleVectorDB` class and loading mechanism from the `examples/` directory should be used as a reference.

## Technical Design
### Data Flow
1. User provides constraints via the CLI.
2. The `main.py` script passes the input to the `FashionAgent`.
3. The `FashionAgent` uses its tools (`agent/tools.py`) to query the FAISS database.
4. The agent composes an outfit based on the query results.
5. The agent passes the selected items to the `ImageGenerator` (`agent/image_generator.py`).
6. The `ImageGenerator` returns an image of the outfit.
7. The agent presents the outfit and image to the user.

## Dependencies and Libraries
- `pydantic-ai`
- `faiss-cpu` (or `faiss-gpu`)
- `google-generativeai`
- `mem0`
- `python-dotenv`
- `fashion-clip`

## Testing Strategy
- Unit tests for the agent tools to ensure they correctly query the database.
- Integration tests for the full outfit recommendation workflow.
- Edge cases to cover: no items found, conflicting constraints.

## Success Criteria
- [ ] The agent can successfully recommend a full outfit based on user constraints.
- [ ] The agent can handle iterative refinement of the outfit.
- [ ] An image of the recommended outfit is generated.
- [ ] The project includes a `README.md` and `.env.example`.

## Notes and Considerations
- The quality of the recommendations will heavily depend on the quality of the FashionCLIP embeddings and the metadata in the database.
- The image generation prompt will need to be carefully crafted to produce good results.
