from pydantic import BaseModel
from typing import List
from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

Intent = ["happy","sad"]

class IntentClassifier:
    def __init__(self, Intent):
        self.intents = Intent

    def classify(self, query: str):
        response = client.chat.completions.create(
        messages = [
            {
                "role": "system",
                "content":(f""" You are an ai assistant and your role is to classify intents behind user query.
                                You need to STRICTLY follow these below rules:
                                    1. Initially figure out the message user want to convey or ask.
                                    2. Think carefully before preceeding 
                                    3. Answer when you are compeltely sure otherwise repeat step 1 or 2.
                                    4. The answer should be from the list of intents given below.
                                    5. Provide me only the intent not reasons
                             User question {query} and List of intents {self.intents}
                                """)

            }
        ],
        model="gpt-3.5-turbo",
        temperature=0
        )
        sql_query = response.choices[0].message.content.strip()
        return sql_query    
ob = IntentClassifier(Intent) 
inp = input("Enter your question")
ans = ob.classify(inp)
print(ans)