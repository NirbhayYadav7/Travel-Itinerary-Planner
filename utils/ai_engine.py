import ollama

def generate_itinerary(user_prompt):
    response = ollama.chat(model="Llama 3.2", messages=[
        {"role": "system", "content": "You are an expert travel planner who creates optimized, budget-friendly itineraries."},
        {"role": "user", "content": user_prompt}
    ])
    return response['message']['content']
