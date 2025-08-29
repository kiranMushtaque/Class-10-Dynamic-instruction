# from agents import Agent, RunContextWrapper, Runner, function_tool, trace
# from pydantic import BaseModel

# from connection import config
# import asyncio
# import rich

# from dotenv import load_dotenv
# load_dotenv()

# ------------------ Example of Local Context ------------------ #

# class CartItems(BaseModel):
#     product: list
#     user_id: int
#     brand: str
#     total_amount: int

# cart = CartItems(product=["Mobile", "Laptop"], user_id="923001234567", brand="apple", total_amount=342398)

# async def MyPersonalFunction(wrapper: RunContextWrapper[CartItems]):
#     return wrapper

# @function_tool
# def products_info(wrapper: RunContextWrapper[CartItems]):
#     print('Checking Context', wrapper)
#     return f'{wrapper.context}'


# ------------------ Example of Dynamic Context ------------------ #

# class Person(BaseModel):
#     name: str
#     user_level: str

# personOne = Person(
#     name = "Ali",
#     user_level="junior"
#     )

# async def my_dynamic_instructions(ctx: RunContextWrapper[Person], agent: Agent):
#     if ctx.context.user_level == 'junior' or ctx.context.user_level == 'mid_level':
#         return """
#             Keep your answers simple and easy to understand.
#         """
#     elif ctx.context.user_level == "PHD":
#         return """ Keep you vocabulary advanced and very hard like your are talking to a PHD level peron """

# personal_agent = Agent(
#     name = "Agent",
#     instructions=my_dynamic_instructions,
# )

# async def main():
#     with trace("Learn Dynamic Instructions"):
#         result = await Runner.run(
#             personal_agent, 
#             'What is light?',
#             run_config=config,
#             context = personOne #Local context
#             )
#         rich.print(result.final_output)


# if __name__ == "__main__":
#     asyncio.run(main())




    # Exercise 1: Medical Consultation Assistant (Intermediate)
from agents import Agent, RunContextWrapper, Runner, trace
from pydantic import BaseModel
from connection import config
import asyncio
import rich
from dotenv import load_dotenv

load_dotenv()

# ---------------- User Context ---------------- #
class User(BaseModel):
    name: str
    user_type: str  # "Patient" or "Medical Student"

# Ask user in terminal
name = input("Enter your name: ")
user_type_input = input("Are you a Patient or Medical Student? ").strip()

user = User(name=name, user_type=user_type_input)

# ---------------- Dynamic Instructions ---------------- #
async def medical_instructions(ctx: RunContextWrapper[User], agent: Agent):
    if ctx.context.user_type.lower() == "patient":
        return """
        Use simple, non-technical language.
        Explain medical terms in everyday words.
        Be empathetic and reassuring.
        """
    elif ctx.context.user_type.lower() == "medical student":
        return """
        Use moderate medical terminology with explanations.
        Include learning opportunities.
        Professional and educational tone.
        """

# ---------------- Create Agent ---------------- #
medical_agent = Agent(
    name="MedicalAssistant",
    instructions=medical_instructions
)

# ---------------- Run Agent ---------------- #
async def main():
    question = input("Ask your medical question: ")

    with trace("Medical Consultation"):
        result = await Runner.run(
            medical_agent,
            question,
            run_config=config,
            context=user
        )
        rich.print("[bold green]AI Answer:[/bold green]", result.final_output)

if __name__ == "__main__":
    asyncio.run(main())



  # Exercise 2: 
from agents import Agent, RunContextWrapper, Runner, trace
from pydantic import BaseModel
from connection import config
import asyncio
import rich
from dotenv import load_dotenv

load_dotenv()

# ---------------- Traveler Context ---------------- #
class Traveler(BaseModel):
    seat_preference: str       # window / aisle / middle / any
    travel_experience: str     # first_time / occasional / frequent / premium

# ---------------- Get User Input ---------------- #
print("Welcome to Airline Seat Preference Assistant!\n")

seat_options = ["window", "aisle", "middle", "any"]
exp_options = ["first_time", "occasional", "frequent", "premium"]

while True:
    seat = input(f"Choose your seat preference ({'/'.join(seat_options)}): ").strip().lower()
    if seat in seat_options:
        break
    print("Invalid input. Please type exactly one of the options.")

while True:
    exp = input(f"Your travel experience ({'/'.join(exp_options)}): ").strip().lower()
    if exp in exp_options:
        break
    print("Invalid input. Please type exactly one of the options.")

traveler = Traveler(seat_preference=seat, travel_experience=exp)

# ---------------- Dynamic Instructions ---------------- #
async def airline_instructions(ctx: RunContextWrapper[Traveler], agent: Agent):
    if ctx.context.seat_preference == "window" and ctx.context.travel_experience == "first_time":
        return "Explain window benefits, scenic views, reassure about flight experience."
    elif ctx.context.seat_preference == "middle" and ctx.context.travel_experience == "frequent":
        return "Acknowledge compromise, suggest strategies, offer alternatives."
    elif ctx.context.travel_experience == "premium":
        return "Highlight luxury options, upgrades, priority boarding."
    else:
        return "General seat advice based on seat preference and travel experience."

# ---------------- Create Agent ---------------- #
airline_agent = Agent(
    name="AirlineBookingAssistant",
    instructions=airline_instructions
)

# ---------------- Run Agent ---------------- #
async def main():
    question = input("Ask your airline question (e.g., Which seat should I choose?): ").strip()

    with trace("Airline Seat Consultation"):
        result = await Runner.run(
            airline_agent,
            question,
            run_config=config,
            context=traveler
        )
        rich.print("[bold green]AI Answer:[/bold green]", result.final_output)

if __name__ == "__main__":
    asyncio.run(main())


  # Exercise 3 :

from agents import Agent, RunContextWrapper, Runner, trace
from pydantic import BaseModel
from connection import config
import asyncio
import rich
from dotenv import load_dotenv

load_dotenv()

# ---------------- Traveler Context ---------------- #
class Traveler(BaseModel):
    trip_type: str          # adventure / cultural / business
    traveler_profile: str   # solo / family / executive / medical_student / doctor

# ---------------- Get User Input ---------------- #
print("Welcome to Travel Planning Assistant!\n")

trip_options = ["adventure", "cultural", "business"]
profile_options = ["solo", "family", "executive", "medical_student", "doctor"]

while True:
    trip_type = input(f"Choose your trip type ({'/'.join(trip_options)}): ").strip().lower()
    if trip_type in trip_options:
        break
    print("Invalid input. Please type exactly one of the options.")

while True:
    profile = input(f"Your traveler profile ({'/'.join(profile_options)}): ").strip().lower()
    if profile in profile_options:
        break
    print("Invalid input. Please type exactly one of the options.")

traveler = Traveler(trip_type=trip_type, traveler_profile=profile)

# ---------------- Dynamic Instructions ---------------- #
async def travel_instructions(ctx: RunContextWrapper[Traveler], agent: Agent):
    if ctx.context.trip_type == "adventure" and ctx.context.traveler_profile == "solo":
        return "Suggest exciting activities, focus on safety tips, recommend social hostels and group tours."
    elif ctx.context.trip_type == "cultural" and ctx.context.traveler_profile == "family":
        return "Focus on educational attractions, kid-friendly museums, interactive experiences, family accommodations."
    elif ctx.context.trip_type == "business" and ctx.context.traveler_profile == "executive":
        return "Emphasize efficiency, airport proximity, business centers, reliable wifi, premium lounges."
    elif ctx.context.traveler_profile in ["medical_student", "doctor"]:
        return "Focus on learning opportunities, workshops, local experiences, networking."
    else:
        return "General travel recommendations based on trip type and traveler profile."

# ---------------- Create Agent ---------------- #
travel_agent = Agent(
    name="TravelPlanningAssistant",
    instructions=travel_instructions
)

# ---------------- Run Agent ---------------- #
async def main():
    question = input("Ask your travel planning question: ").strip()

    with trace("Travel Planning Consultation"):
        result = await Runner.run(
            travel_agent,
            question,
            run_config=config,
            context=traveler
        )
        rich.print("[bold green]AI Answer:[/bold green]", result.final_output)

if __name__ == "__main__":
    asyncio.run(main())
