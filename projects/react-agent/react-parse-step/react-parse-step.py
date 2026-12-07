import re 
def parse_react_step(text: str) -> dict:
    """
    Returns thought, action, action_input, and final_answer in a dictionary.
    """
    # Mapping Fields From Raw text 
    # To Normalised Fields
    
    field_mapping   = {
        "Thought:" : "thought" , 
        "Action:" : "action" , 
        "Action Input:" : "action_input" , 
        "Final Answer:" : "final_answer"
    }

   # ReAct step for each Input 
    re_Act_fields = {key : None for  key in field_mapping.values()}

    #  Dividing Fields from text 
    lines = re.split(r"\r|\n" , text)

    for line in lines :
        for  text_f , reAct_f in field_mapping.items():
            if line.strip().startswith(text_f) and re_Act_fields[reAct_f] is None :
                re_Act_fields[reAct_f] = line.replace(text_f , "").strip()
                break



    return re_Act_fields
                
                
    
        
            
        

    

    
    