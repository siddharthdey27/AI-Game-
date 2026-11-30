# Technical decisions

1. FastAPI provides the requested API with minimal code.
2. YAML stores the editable world.
3. JSON files preserve sessions across restarts.
4. Small action dictionaries and if-statements enforce rules; AI cannot edit state directly.
5. `MOCK_LLM=1` provides a no-service fallback.
