# Architecture

```text
User Task
   |
   v
Task Router
   |
   +--> Planner Agent   -> milestones and assumptions
   +--> Coder Agent     -> scripts and implementation plan
   +--> Debugger Agent  -> failure modes and diagnostics
   +--> DevOps Agent    -> VPS/deployment requirements
   +--> Reviewer Agent  -> quality score and risks
   |
   v
Result Aggregator
   |
   v
JSONL Results + Dashboard + Human Feedback
```

## Evaluation Plan

Each model response can be scored on:

- task decomposition
- correctness
- actionability
- latency
- cost efficiency
- safety and reliability
- usefulness for developers

## MiMo Integration

The live API client is intentionally OpenAI-compatible so the same prompts can be tested across MiMo and other model providers.
