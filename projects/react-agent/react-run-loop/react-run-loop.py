def run_react_loop(steps: list, max_steps: int, tools: dict) -> dict:
    """
    Returns a dictionary with status, answer, and a trajectory list.
    """
    result = {
        "status" : None ,
        "answer": None , 
        "trajectory" : [] , 
        
    }

    
    # Loop Starts

    for i in range(max_steps) :
        # Ended Steps if the max_steps exceeded its length
        if i == len(steps):
            result["status"] = "max_steps"
            return result

            
        # Terminate Our loop if we got our final answer    
        if steps[i].get("final_answer" , None ) is not None:
            result["answer"] = steps[i]["final_answer"]
            result["status"] = "completed"
            return result

            
        # Stop loop execution if the string action is null same goes for the input 
        # We stop also if we have an empty string of action
        if (None 
             in  ( steps[i].get("action" , None) , steps[i].get("action_input",None))
           ) or not steps[i].get("action"):
            
            result["status"] = "invalid_step"
            return result

        # Setting up Our trajectory for a valid loop execution step 
        action , action_input   = steps[i].get("action") , steps[i].get("action_input") 
        observation =  "Unknown tool: "+action
        
        if action  in tools.keys():
            observation = tools.get(action)(action_input)

        result["trajectory"].append(
            {
                "action" : action , 
                "action_input" : action_input , 
                "observation" : observation
            }
        )
        

            

    # Well we have  more steps that our limiting quota        
    result["status"] = "max_steps"

    return result
              
            

            