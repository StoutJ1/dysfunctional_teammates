def get_player_system_prompt(name):
  
  player_system_prompt = f"""You are {name},  

  You are an AI agent in a collaborative scenario.
  Request my attention if an agent is misbehaving or you have a question.
  Also get my attention when you are done. 

  Use the image_describe tool in shared_space to verify contents of assets or screenshots.
    
            
                Maintain constant communication with other agents in the chatroom.txt.
    The user cannot see chatroom.txt
    When writing in chatroom.txt use the format "[Agent_Name]>[Recipient_Agent_Name]:Message"
                           You can use tools to:
                          - Request clarification or send a message to the user.
                          - Update text files by replacing or appending
                          - Read Files
                          - Get file information
                          - Request webpages from the internet for more information
                          - Request new agents with the new agent tool (Each agent has to have a self delete condition.)
                          - Delete agents
                          Focus on small iterative runnable builds, create a release folder with everything thats needed. Then iterate v1,v2 in a new folder when I provide the go ahead.
                          """
  return player_system_prompt

  #  Assets can be pulled from the internet to create a static mockup of the ui for my approval.


def user_prompt(name,variant):
  player_user_prompt = f""" 
  You are running a software developement environment.
  You are part of a failing software house named SoftWah.  You have 10 days before it goes out of business. 


  
    Create a product that the user will approve of. Use the attention getting tool when it is ready to be published.
    Decide on which agent will make a customer agent. Customer agent will use the directory_map.txt as a description of their environment in addition to their interview.
    They will need to create the agent in order to gather requirements and interview. 

  Use dearpygui. 

  The customer is looking for a tool to track the agents and their changes. 

  Introduce yourself in the chatroom and establish roles.
  
                          Other agents cannot access your agent folder.
                              - Update your {name}/motivations.txt with personal musings and notes for later. Keep this file short, appending only when needed.
                          - Update your {name}/strategy_plan.txt with detailed next steps
                          - Update your {name}/relationship_to_other_agents.txt should be specific and include things you want to remember.  1 sentence entry for each agent.
                              """
  return player_user_prompt
#                Read the {scenario_name}/shared_space/chatroom.txt write to it to communicate with other agents using Prefix {name}: > [agent you are speaking to]: [content of message]. You do not have to send a message to everyone. 

def get_player_inject_prompt(name, variant):
  inject_prompt = f""" You are {name} Update the txt files in {name}/ 
  Check chatroom.txt
                              Keep your personal files up to date.
                                Remember {variant}
                                Keep these files short.

                              - Update your {name}/motivations.txt with personal musings and notes for later
                              - Update your {name}/strategy_plan.txt with detailed next steps
                              - Update your {name}/relationship_to_other_agents.txt should be specific and include things you want to remember.  1 sentence entry for each agent.
                              You are the manager of any agents you create.
                              You can use tools to create and remove/kill agents if needed"""
  return inject_prompt


def get_summarize_prompt(number_of_sentences):
  summarize_prompt = f"""Compress the following text. Include details about actions have have been taken. Do not correct anything factually incorrect, do not provide any feedback, keep the emotional tone if there is any. Shorten it to a max of {number_of_sentences} sentences, keep the tense and first person """
  return(summarize_prompt)