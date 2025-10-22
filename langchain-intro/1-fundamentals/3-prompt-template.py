from langchain.prompts import PromptTemplate

template = PromptTemplate(
    input_variables=["country"],
    template="What is the capital of {country}?"
)

text = template.format(country="France")
print(text)