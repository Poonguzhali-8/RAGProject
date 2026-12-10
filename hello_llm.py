import sys
from openai import OpenAI

client=OpenAI()
system_prompt='You are concise'
MODEL='gpt-4o-mini'

def call(question: str, system=system_prompt, temperature: float=0) -> str:
    """Single LLM Call, Returns the assistant's reply"""
    response= client.chat.completions.create(
        model=MODEL, 
        messages= [{'role':'system', 'content':system},{'role':'user','content': question}],
        temperature=temperature)
    
    return response

def ask(question: str, system=system_prompt, temperature=0):
    response=call(question,system,temperature)
    
    return response.choices[0].message.content

if __name__=="__main__":
    if len(sys.argv)<2:
        print("Usage: hello_llm.py 'Type a question here' ")
        sys.exit(1)
    
    question=sys.argv[1]
    answer=ask(question)
    print(answer)
    
