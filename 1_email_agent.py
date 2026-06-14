from crewai import Agent, Task, Crew 
from crewai import LLM 


model_name = "ollama/gemma4:31b-cloud"

llm  = LLM(
    model      =model_name,
    temperature=0.1
)

llm.call("Who invented transcendtial meditation.")

email_assistant = Agent(
    role     ="Email Assistant Agent",
    goal     ="Improve emails and make them sound professional and clear",
    backstory="A highly experienced communication expert skilled in professional email writing",
    verbose  =True,
    llm      =llm,
)

original_email = """
hey team, just wanted to tell u that the demo is kind of ready, but there is still stuff left. Maybe we can show what we have and say rest is WIP. Let me know what you think. thanks 
"""

email_task = Task(
    description    =f"""Take the following rough email and rewrite it into a professional and polish version. 
    Expand abbreviations:
    '''{original_email}'''
    """,
    agent          =email_assistant, 
    expected_output="A professional written email with proper formatting and contetnt."
    
)

crew = Crew(
    agents =[email_assistant],
    tasks  =[email_task],
    verbose=True
)

result = crew.kickoff()
print(result)