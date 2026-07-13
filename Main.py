from groq import generate_response
def reinforcement_learning_activity():
    print("===REINFORCEMENT LEARNING ACTIVITY===")
    prompt = input("Enter your prompt for the model(e.g:define a lion)")
    if not prompt:
        print("Please enter a prompt.")
        return
    initial_response = generate_response(prompt,temperature=0.3,max_tokens=1024)
    print(f"Initial response from the model:\n {initial_response}")
    try:
        rating=int(input("Rate the response from 1 to 5(1=bad, 5=excellent): "))
        if rating < 1 or rating > 5:
            print("Invalid rating. Using 3.")
            rating = 3
    except ValueError:
        print("Invalid rating. Using 3.")
        rating = 3
    feedback = input("Enter feedback for improvement: ").strip()
    improved_response = f"{initial_response} (improve with your feedback: {feedback})"
    print(f"Improved response from the model:\n {improved_response}")
def role_based_prompt_activity():
    print("===ROLE-BASED PROMPT ACTIVITY===")
    category=input("Enter a category for the prompt(e.g:animals,technology,history): ").strip()
    item = input(f"Enter an item in the category '{category}' for the prompt(e.g: if category is animals, item can be lion): ").strip()
    if not category or not item:
        print("Please enter both category and item.")
        return
    teacher_prompt = f"You are a teacher. Explain the '{item}' in the context of '{category}' to a student."
    expert_prompt = f"You are an expert in '{category}'. Provide a detailed explanation of '{item}'."
    teacher_response = generate_response(teacher_prompt,temperature=0.3,max_tokens=1024)
    expert_response = generate_response(expert_prompt,temperature=0.3,max_tokens=1024)
    print(f"Teacher's response:\n {teacher_response}")
    print(f"Expert's response:\n {expert_response}")
def run_activities():
    while True:
        print("\nChoose an activity:")
        print("1. Reinforcement Learning Activity")
        print("2. Role-Based Prompt Activity")
        print("3. Exit")
        choice = input("Enter your choice (1/2/3): ").strip()
        if choice == '1':
            reinforcement_learning_activity()
        elif choice == '2':
            role_based_prompt_activity()
        elif choice == '3':
            print("Exiting the program.")
            break
        else:
            print("Invalid choice. Please try again.")    
if __name__ == "__main__":
    run_activities()            