conversations = {}

def store_message(convo_id, role, content):
    if convo_id not in conversations:
        conversations[convo_id] = []
    conversations[convo_id].append({
        "role": role,
        "content": content
    })

def get_history(convo_id):
    return conversations.get(convo_id, [])
