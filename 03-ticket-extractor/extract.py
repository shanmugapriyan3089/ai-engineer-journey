import ollama
from typing import Literal
from pydantic import BaseModel

class Ticket(BaseModel):
    problem: str
    urgency: Literal["Low","Medium","High"]

ticket = input("Customer message:")

reply = ollama.chat("llama3.2",messages = [
    {"role": "system", "content": "Tell me the problem and the urgency of this customer message."},
    {"role": "user", "content": ticket}
], format=Ticket.model_json_schema())

result = Ticket.model_validate_json(reply["message"]["content"])

print("Problem:", result.problem)
print("Urgency:", result.urgency)

if result.urgency == "High":
    print("ALERT: call the customer now!")
else:
    print("Added to the normal queue.")