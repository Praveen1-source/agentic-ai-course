def student_agent(question):
    """Return a rule-based response for a student's college-related query."""
    question = question.lower()

    if "timing" in question or "timings" in question:
        return "College timing is 9 AM to 4 PM."X

    elif "assignment" in question:
        return "Complete the assignment before the subject deadline and submit it in the required format."

    elif "placement" in question:
        return "Prepare aptitude, Python, communication skills, and practice interviews regularly."

    elif "exam" in question:
        return "Prepare unit-wise notes and practise previous questions."

    elif "course" in question or "subject" in question:
        return "For CSE, useful courses include Python, Data Structures, DBMS, Operating Systems, Web Development, and Machine Learning."

    elif "timetable" in question or "study plan" in question:
        return "Use a study timetable: 8 AM revision, 10 AM problem practice, 2 PM project work, and 7 PM recap."

    elif "project" in question:
        return "A suitable beginner project is a student assistant, attendance tracker, library system, or expense manager."

    elif "interview" in question:
        return "For interview preparation, revise core subjects, solve coding problems, build projects, and practise explaining your resume."

    else:
        return "Sorry, I need more information. Try asking about timings, assignments, placements, exams, courses, projects, interviews, or study timetables."


def main():
    print("AI STUDENT ASSISTANT")

    while True:
        user_input = input("\nAsk your question: ")

        if user_input.lower() == "exit":
            print("Thank you!")
            break

        response = student_agent(user_input)
        print("Agent:", response)


if __name__ == "__main__":
    main()



"""1. UNDERSTAND AI AGENTS

Artificial Intelligence:
Artificial Intelligence is the field that enables computers to perform tasks requiring human-like abilities, such as learning, reasoning, perception, language understanding, and problem-solving.

AI agent:
An AI agent is a system that observes an environment, makes decisions, and takes actions to achieve a goal.

Chatbot vs AI agent:
A chatbot mainly handles conversation and produces responses. An AI agent can additionally plan, use tools, interact with systems, and take goal-oriented actions.

Autonomous decision-making:
Autonomous decision-making means choosing and performing actions independently according to goals and available information, without needing a human for every step.

2. AGENT COMPONENTS

Goal: Help students with common college-related queries.
Input: A typed question from a student.
Brain/logic: student_agent() processes keywords and selects a response.
Tools: Python input/output and functions. It does not currently call external tools or APIs.
Output: A useful text response displayed in the terminal.

3. STUDENT EXTENSION TASK

Feature 1: Course recommendations
Implementation: The student_agent() function checks for the keywords "course" or "subject" and recommends useful CSE courses such as Python, Data Structures, DBMS, and Machine Learning.
Test question: Can you recommend some CSE courses?

Feature 2: Study timetable suggestions
Implementation: The function checks for "timetable" or "study plan" and returns a sample daily schedule.
Test question: Suggest a study timetable.

Knowledge Check:
1. What is the main purpose of an AI agent?
•	A. Only display information
•	#B. Work toward a goal by observing, deciding and acting
•	C. Store files
•	D. Design websites

2. Which component helps an agent perform an external task?
•	#A. Tool
•	B. Font
•	C. Monitor
•	D. Keyboard

3. What is the role of memory in an AI agent?
•	A. Change screen colour
•	#B. Retain relevant previous information
•	C. Increase screen size
•	D. Compile Python

4. Which programming language is used in this practical?
•	A. HTML
•	B. CSS
•	#C. Python
•	D. SQL

5. What can distinguish an AI agent from a basic rule-based chatbot?
•	#A. It can plan and take actions using tools
•	B. It only displays text
•	C. It cannot receive input
•	D. It only works offline



Agent Behavior Reflection:
- The program does not plan a sequence of actions.
- It does not call external tools or APIs.
- It does not remember previous conversations.
- It could become more autonomous with natural language understanding, persistent memory, tool calling, task planning, and integration with external college systems.

Student Reflection:
Most challenging part:
The most challenging part was designing clear conditions for matching different student questions without making the keyword checks too limited.

Feature to add next:
I would add calendar integration so the agent could check deadlines and recommend actions based on upcoming dates.

Real-world problem:
An AI agent could solve the problem of first-response customer support by identifying customer issues, retrieving account information, using approved tools, and escalating complex cases to human staff.

Short Explanation:
This program is a beginner rule-based AI agent. It repeatedly reads a question from the terminal. The student_agent() function converts the question to lowercase and compares it with keywords. When a keyword matches, the function returns a relevant college-related answer. Otherwise, it returns a fallback message. The while loop continues until the student types "exit". The added course and timetable features demonstrate how new rules can extend the agent.



project explaination:
1. The student_agent() function receives a student's question and converts it into lowercase using lower().
2. It uses if-elif-else conditions to identify keywords in the student's question.
3. Based on the keyword, it provides suitable answers about college timings, assignments, placements, exams, and courses.
4. It also gives suggestions for study timetables, projects, and interview preparation.
5. If the question does not match any condition, it displays a default message asking for more information.
6. The main() function displays the title AI STUDENT ASSISTANT and continuously accepts questions from the user.
7. If the user types exit, the program stops and displays "Thank you!".
8. Finally, student_agent() returns the appropriate response, which is displayed using print()
"""
