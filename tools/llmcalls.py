from dotenv import load_dotenv
import os
load_dotenv()


class LLMCALLS:
    def __init__(self):
       self.__api_key = os.getenv("API_KEY")
    
    def get_api_key(self):
        return self.__api_key