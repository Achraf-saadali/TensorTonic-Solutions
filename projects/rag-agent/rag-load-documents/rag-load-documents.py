def chunk_document(text, chunk_size, overlap):
    """
    Returns: normalized overlapping text chunks
    """
    
    result = []
    chunks = text.split()
    n = len(chunks)
    step = chunk_size - overlap
    for i in range(0,n , step):
        left = i
        right = i+chunk_size
        chunk = " ".join(chunks[left : right])
        result.append(chunk)
        if right >= n :
            break
        
        

    return result
        