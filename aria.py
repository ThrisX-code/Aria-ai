import os
import openai

# Configure OpenAI client using environment variable
client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

print("========================================")
print("     ARIA CORE INTERFACE INITIALIZED     ")
print("========================================")

def get_aria_response(prompt):
    try:
        response = client.chat.completions.create(
            model="gpt-4", 
            messages=[
                {"role": "system", "content": "You are ARIA, a highly advanced terminal AI assistant."},
                {"role": "user", "content": prompt}
            ]
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error connecting to ARIA core link: {e}"

def main():
    while True:
        try:
            user_input = input("ARIA_CORE > ")
            if user_input.lower() in ['exit', 'quit']:
                print("Shutting down secure links. Goodbye.")
                break
            
            if not user_input.strip():
                continue
                
            print(f"Processing command: '{user_input}'...")
            reply = get_aria_response(user_input)
            print(f"ARIA: {reply}\n")
            
        except (KeyboardInterrupt, EOFError):
            print("\nSession terminated safely.")
            break

if __name__ == "__main__":
    main()