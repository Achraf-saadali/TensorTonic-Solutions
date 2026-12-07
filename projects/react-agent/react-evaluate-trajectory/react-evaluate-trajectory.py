def evaluate_agent_trajectory(actual_calls: list, expected_calls: list, mode: str, max_steps: int) -> dict:
    """
    Returns a dictionary with boolean pass/budget flags and integer step counts.
    """

    result = {
        "passed" : None , 
        "matched_steps": None  , 
        
        "required_steps" : len(expected_calls)  , 
        "extra_steps"  : max(0,-len(expected_calls)+len(actual_calls)) , 
        "within_budget" : max_steps >= len(actual_calls)
    }


    if mode == "strict" :
        result["passed"] = ((len(expected_calls) == len(actual_calls)) 
                            and
                            all(e_c == a_c for a_c , e_c in zip(actual_calls , expected_calls))
                            and result["within_budget"]
)       
        matched_steps = 0 
        for a_c , e_c in zip(actual_calls , expected_calls):
            
            matched_steps += int(a_c == e_c)
        result["matched_steps"] = matched_steps

        return result
        
                
        
    elif mode == "ordered_subset" :
        passed = result["within_budget"]
        count = 0 

        if not passed :
            result["passed"] = False

        else :
            try :
                start_ac_index = actual_calls.index(expected_calls[0])
                e_c_len = len(expected_calls)
                a_c_len = len(actual_calls)
                i = 0
                while i < e_c_len and start_ac_index <a_c_len:
                    if expected_calls[i] != actual_calls[start_ac_index]:
                        break
                    count +=1    
                    i += 1
                    start_ac_index += 1
                if start_ac_index == a_c_len and i == e_c_len :
                    result["passed"] = True
                
            except Exception as e:
                pass
                

            if  result["passed"] is None :
                result["passed"] = False

            result["matched_steps"] = count

        return result

    return result
        
           

        
        

        

        
            



        
        
        
        
    
    
    
    return result
            




    
        
        