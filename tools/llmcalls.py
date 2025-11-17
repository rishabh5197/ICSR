from dotenv import load_dotenv
import os
from groq import Groq
# client = Groq()
load_dotenv()


class LLMCALLS:
    def __init__(self, user_query):
       self.__api_key = os.getenv("API_KEY")
       self.__base_url = os.getenv("base_url")
       self.__model_name = os.getenv("model_name")
       self.__role = os.getenv("role")
       self.user_query = user_query
    
    def get_api_key(self):
        return self.__api_key

    def model_response(self):
        client = Groq(api_key=self.__api_key)
        completion = client.chat.completions.create(model=self.__model_name,messages=[
                            {
                                "role": self.__role,
                                "content": self.user_query
                            }
                        ],
                        temperature=0,
                        max_completion_tokens=131072,
                        top_p=1,
                        # stream=True,
                        stop=None
                    )
        return completion.choices[0].message.content   