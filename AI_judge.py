from google import genai
from dotenv import load_dotenv
import os
import json
load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

rounds=int(input("number of rounds you want to play : "))

    
system_prompt="""
the user move will be free text so get the move user wants to make from it ["rock","paper","scissors","bomb"]
you are judge for game Rock-Paper-Scissor Plus where
Valid moves are:
rock
paper
scissors
bomb (can be used only once)
rules:
bomb beats everything
bomb vs bomb → draw
If the move is unclear or ambiguous → mark as UNCLEAR
Invalid or unclear moves waste the turn
if the bomb_used is true and then the user tries that move its invalid 
based only this you have to judge the moves if you cant decide return unclear 
do strict judging based on the rules only 
"""
try:
    bomb_used=False
    for i in range(rounds):
        query=input("your move : ")
        user_input=f"""
        user move={query}
        round ={i}
        bomb used={bomb_used}        
"""
        user_prompt=f"""
first you make a random move from ["rock | paper | scissors | bomb"] your side but dont use bomb twice and then judge 
AI_move: your answer

user input={user_input}
important= Return ONLY a single valid JSON object nothing else
response_schema:
{{
  "winner": "BOT | USER | DRAW | UNCLEAR",
  "bot_move": "rock | paper | scissors | bomb",
  "bomb_used": true | false,
  "round":{i} ,
  "user move":"rock | paper | scissors | bomb | invalid | unclear"
}}
winner = bot_move = user move= String,round =integer,bomb_used=boolean
"""
        prompt=f"""
{system_prompt}
{user_prompt}
    """
        response=client.models.generate_content(
            model="gemini-2.5-flash", contents=prompt
        )
        raw_text = response.candidates[0].content.parts[0].text
        try:
            output = json.loads(raw_text)
        except json.JSONDecodeError:
            # print(raw_text)
            textt=""""""
            start=False
            for i in raw_text:
                if i == "{":
                    start=True
                elif i=="}":
                    start=False
                    textt=textt+"}"
                else:
                    pass
                if start:
                        textt=textt+i
                else:
                        pass
            # print(textt)
            output = json.loads(textt)
        if output["bomb_used"]:
            bomb_used = True
        print(f"round {output["round"]+1} winner is {output["winner"]} bot move: {output["bot_move"]} user move: {output["user move"]}")
except Exception as e :
    print(e)


