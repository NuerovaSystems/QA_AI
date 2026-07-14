import csv
import random
import difflib
import wikipedia
import datetime

def load_qa_csv(filepath):
    qa = {}
    with open(filepath, newline='', encoding='utf-8') as csvfile:
        reader = csv.reader(csvfile)
        for row in reader:
            if len(row) < 2:
                continue
            question, answer = row[0].lower(), row[1]
            if question in qa:
                qa[question].append(answer)
            else:
                qa[question] = [answer]
    return qa


def get_fun_fact():
    facts = [
        "Honey never spoils.",
        "Bananas are berries, but strawberries are not!",
        "A group of flamingos is called a flamboyance.",
        # Add more...
    ]
    return random.choice(facts)

def get_joke():
    jokes = [
        "Why did the scarecrow win an award? Because he was outstanding in his field!",
        "Why do programmers prefer dark mode? Because light attracts bugs!",
        # Add more...
    ]
    return random.choice(jokes)

def get_best_match(user_input, qa_dict):
    user_input = user_input.lower().strip()

    # 1. Exact
    if user_input in qa_dict:
        return random.choice(qa_dict[user_input])

    # 2. Fuzzy
    close = difflib.get_close_matches(user_input, qa_dict.keys(), n=1, cutoff=0.6)
    if close:
        return random.choice(qa_dict[close[0]])

    # 3. Wikipedia fallback
    try:
        summary = wikipedia.summary(user_input, sentences=2)
        return summary
    except:
        pass

    # 4. Math calculation (super basic)
    if any(ch in user_input for ch in "+-*/") and any(c.isdigit() for c in user_input):
        expr = ''.join(c for c in user_input if c in "0123456789+-*/.() ")
        try:
            result = eval(expr, {"__builtins__":{}})
            return f"The answer is {result}."
        except:
            pass

    # 5. Date/time
    if "time" in user_input:
        now = datetime.datetime.now().strftime("%H:%M:%S")
        return f"The current time is {now}."
    if "date" in user_input or "day" in user_input:
        today = datetime.datetime.now().strftime("%A, %B %d, %Y")
        return f"Today is {today}."

    # 6. Fun fact
    if "fact" in user_input:
        return get_fun_fact()

    # 7. Joke
    if "joke" in user_input or "funny" in user_input:
        return get_joke()

    # 8. Still nothing? Try interactive "learning"
    return "Sorry, I don't know how to answer that yet. Would you like to teach me? (answer: type your response, or 'no')"


if __name__ == "__main__":
    qa = load_qa_csv("qa.csv")
    print("👋 Hi! What's your name?")
    name = input("> ").strip()
    print(f"Hi {name}! Type 'quit' or 'bye' to exit.")

    while True:
        user = input(f"{name}: ").strip()
        if user.lower() in ("quit", "bye", "exit"):
            print("AvaAI: Goodbye! Have a Fabulous day!")
            break
        answer = get_best_match(user, qa)
        print(f"AvaAI: {answer}")