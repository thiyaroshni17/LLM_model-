import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain, SequentialChain

load_dotenv()
api_key = os.getenv("SECRET_KEY")

llm = ChatOpenAI(
             temperature=0.6,
             openai_api_key=api_key,
             base_url="https://openrouter.ai/api/v1",
             model="deepseek/deepseek-chat-v3.1:free",
             )

prompt_template_name = PromptTemplate(
    input_variables=["cuisine"],
    template="I want to open a restaurant for {cuisine} food.suggest a fancy name for this.give me only the name without any explanation and only one name",
)
name_chain = LLMChain(llm=llm, prompt=prompt_template_name,output_key="restaurant_name")
prompt_menu_name = PromptTemplate(
    input_variables=["restaurant_name"],
    template="suggest me some  menu items for a restaurant named {restaurant_name}.give me only the items without any explanation and list 10 comma separated menu items only",
)
menu_chain = LLMChain(llm=llm, prompt=prompt_menu_name,output_key="menu_items")

chain = SequentialChain(
    chains=[name_chain, menu_chain],
    input_variables=["cuisine"],
    output_variables=["restaurant_name", "menu_items"]
)


