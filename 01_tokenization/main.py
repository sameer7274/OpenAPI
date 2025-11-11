import tiktoken

enc=tiktoken.encoding_for_model("gpt-4o")

text="Hey I am sameer Raj"

tokens=enc.encode(text)
print(tokens)