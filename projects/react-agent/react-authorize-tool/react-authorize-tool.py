def authorize_tool_call(tool_name: str, arguments: dict, policies: dict, approved: bool) -> dict:
    """
    Returns allowed, reason, and a missing-key list in a dictionary.
    """
    missing = []
    result = {
        "allowed" : False, 
        "reason" : None  ,
    "missing" : missing
    }

    if tool_name not in policies.keys():
        result["reason"] = "unknown_tool"
        return result
        
    tool_policy = policies.get(tool_name)
    
    for field in tool_policy["required_fields"]:
        if field not in arguments.keys():
            missing.append(field)
            
    if missing :
        result["reason"] = "missing_arguments"
        return result

    if not tool_policy["requires_approval"] or approved :
        result["reason"] = "allowed"
        result["allowed"] = True
        return result

    result["reason"] = "approval_required"
    

    return result
        
        
        
        