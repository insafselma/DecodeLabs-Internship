# AI-ChatBot for DecodeLabs 
# DecodeBot : your friendly AI assistant 
This project is a a basic chatbot built in Python built on explicit instructions, ensuring 100% hard-coded safety and zero hallucination risk.
It simulates human interaction through pure programmatic decision-making and a continuous digital loop.
## Core architecture: IPO model :
The system follows the Input-Process-Output (IPO) framework to ensure a transparent and controlled AI system: 

/1  Input (Sanitization & Normalization):
.Captures raw user feed.
.Applies a Sanitization Engine using .lower() and .strip() to normalize inputs and ensure the logic remains deterministic

/2  Process (The Logic Skeleton):
.Uses Hash Maps (Dictionaries) for intent matching

/3  Output (Feedback Loop):
.Generates responses based on matched intents.
.Implements an Atomic Operation via the .get() method to handle both lookup and a default fallback response in a single step

## Features 
.Handles greetings : hello, hi
.Responds to: how are you , thank you , yes/no questions 

## How to run ?
To interact with this DecodeBot you need to :
.Make sure you have Python installed 
.Clone the repo
.Run the code on terminal / Vs code 
.Type a message for a determinist response , or exit to shut down the loop .
