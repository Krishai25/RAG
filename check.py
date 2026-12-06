from dotenv import load_dotenv
import os
load_dotenv()
apikey=os.getenv("GROQ_API_KEY")
print(apikey)