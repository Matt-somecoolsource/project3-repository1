import google.generativeai as genai
genai.configure(api_key="AIzaSyAuGe3DLBOd7D8teqqFDGWvoiPe-QzQ2aQ", transport="rest")
print("Library imported successfully! 🚀")

model = genai.GenerativeModel(
    model_name="models/gemini-3-flash-preview",
    system_instruction="Imagine you as a researcher of a team. You need to be able to grab sufficient information about the question when you are given a question by the manager system, and then return the information to the manager system in the form of bullet points and simplified answers." # <--- What should go here?
)

response = model.generate_content("What is the capital of France?")
print(response.text)