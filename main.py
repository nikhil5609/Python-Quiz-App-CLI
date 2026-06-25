import json
from google import genai
import os
import sys
from dotenv import load_dotenv
load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


class Question:
    def __init__(self,qu,options,correct_option,explanation):
        self.que = qu
        self.options = options
        self.correct_option = correct_option + 1
        self.explanation = explanation

ai_instruction = """
You are a computer science quiz generator.

Generate exactly one multiple-choice question.

Rules:
- The question must be about computer science or programming.
- The question must contain at most 15 words.
- Provide exactly 4 options.
- Exactly one option must be correct.
- Include a short explanation (maximum 20 words).
- Return ONLY valid JSON.
- Do not include markdown, code blocks, or extra text.

Output format:
{
  "question": "...",
  "options": ["...", "...", "...", "..."],
  "answer": 2,
  "explanation": "..."
}
"""

score = 0

while True:
    try:
        print("Thinking...")
        interaction = client.interactions.create(
        model="gemini-2.5-flash",
        system_instruction=ai_instruction,
        input="Generate exactly 10  quiz question from  Operating System , Networking , DBMS , OOPS , DSA , AI and give answer in list of dict format Return ONLY a JSON array.",
        )

        response = json.loads(interaction.output_text)
        for res in response:
            qu = Question(res["question"],res["options"],res["answer"],res["explanation"])
            print(f"\nQ. {qu.que}")
            for i, option in enumerate(qu.options, 1):
                print(f"{i}. {option}")
            user_answer = int(input("Enter Correct Option Number: "))
            if(qu.correct_option == user_answer):
                print("Correct Answer")
                score += 1
            else:
                print("Wrong Answer")
            print(f"Explanation: {qu.explanation}")
            move_next = input("Want Next Question? Y/N ")
            if(move_next != 'Y' and move_next != 'y'):
                print("Total Correct Answers: ",score);
                sys.exit();
    except Exception as e:
        print("Error:", e)
        print("Something Went Wrong, Try Again later")
        break;