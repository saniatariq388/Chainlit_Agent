# # 1st method
# import chainlit as cl
# #------------------------
# # start ky foran bad
# #.send() screen pr nazar ata

# @cl.on_chat_start
# async def my_start():
#   await cl.Message(content="hello, i am Sania").send()


# #-----------------

# @cl.on_message
# async def my_message(msg: cl.Message):
#     user_input = msg.content
#     await cl.Message(content= user_input).send() # screen pr nazr araha h

#----------------------------------------



#-----------------2nd task-------------


import os
from agents import Agent, Runner, AsyncOpenAI, OpenAIChatCompletionsModel,set_tracing_disabled
from dotenv import load_dotenv
import chainlit as cl

#--------
load_dotenv()
set_tracing_disabled(disabled=True)

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

#------------
history= []
#------------------------------
#AI SETTING model ko raky ga apny andr

models = {
  "DeepSeek":"deepseek/deepseek-r1-0528:free" ,
  "Mistral": "mistralai/devstral-small:free",
  "Google": "google/gemma-3n-e4b-it:free",
  "Meta": "meta-llama/llama-3.3-8b-instruct:free"
}

#--------------
@cl.on_chat_start
async def start_message():

 await cl.Message(content='"hello').send()

 settings = await cl.ChatSettings(
  #class layta
  [
     #class
     cl.input_widget.Select(
      id="Model",
      label= "Choose Any LLM Model", #heading
      values = list(models.keys()),
      initial_index = 0
     )
  ]
 ).send()
 
 await setup_chat(settings)

#-----------------
# jab model change kry gy func call hoga automatically

@cl.on_settings_update
async def setup_chat(settings):
  model_name = settings["Model"]
  #local storage lika user sessions used in chainlit by default bana hota
  cl.user_session.set("model", models[model_name])

  await cl.Message(content=f"you have selected {model_name} Ai model.").send()
    


#--------------
@cl.on_message
async def my_message(msg: cl.Message):
  user_input = msg.content
  #save conversation in history
  history.append(
    {"role":"user", "content": user_input}
  # ,{"role":"assistant": "agent", "content": result.final_Output}
  )

  #-----------------------------
  selected_model = cl.user_session.get("model")
  client = AsyncOpenAI(
     api_key=GEMINI_API_KEY,
     base_url="https://openrouter.ai/api/v1"
   )
   #-----------------

  agent = Agent(
     name= "my_agent",
     instructions= "You are a helpful assistant",
     model= OpenAIChatCompletionsModel(model=selected_model, openai_client=client)
  )
  result = Runner.run_sync(agent, history)
  await cl.Message(content=result.final_output).send()

















  #----------------deploy--chainlit----------
  #free 500 hours one month railway deployment daita