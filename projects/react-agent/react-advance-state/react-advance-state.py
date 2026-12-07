def advance_agent_state(
    state: dict,
    step: dict,
    observation
) -> dict:
    """
    Return a new state after one agent decision.
    """

    # Copy the state while preserving other existing fields
    result = state.copy()

    result["scratchpad"] = state.get("scratchpad", "")

    # Copy the list and its existing record dictionaries
    result["trajectory"] = [
        entry.copy()
        for entry in state.get("trajectory", [])
    ]

    thought = step.get("thought", "")
    final_answer = step.get("final_answer")

    # Case 1: The agent has finished
    if final_answer is not None:
        result["status"] = "completed"
        result["final_answer"] = final_answer

        result["scratchpad"] += (
            f"Thought: {thought}\n"
            f"Final Answer: {final_answer}"
        )

        return result

    # Case 2: The agent must continue
    result["status"] = "running"
    result["final_answer"] = None

    action = step["action"]
    action_input = step["action_input"]

    result["scratchpad"] += (
        f"Thought: {thought}\n"
        f"Action: {action}\n"
        f"Action Input: {action_input}\n"
        f"Observation: {observation}\n"
    )

    result["trajectory"].append({
        "action": action,
        "action_input": action_input,
        "observation": observation
    })

    return result