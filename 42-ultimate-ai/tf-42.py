from openai import OpenAI

client = OpenAI()

prompt = """
Write a complete, standalone Python script that performs the following task:
1. Takes a text file path as a command-line argument (sys.argv[1]).
2. Reads '../stop_words.txt' (comma-separated list of stop words).
3. Reads the input text file.
4. Counts the frequency of words in the text file.
   - Case insensitive (convert to lowercase).
   - Ignore words that are in the stop_words list.
   - Ignore words with fewer than 2 characters.
5. Prints the top 25 most frequent words in the format: "word - count".
   - Sort by frequency (descending).
6. Do not use any external libraries (like numpy, pandas), only Python standard library.
7. The output should be strictly the list of words, nothing else.

Return ONLY the python code, no markdown formatting, no explanation.
"""

response = client.chat.completions.create(
    model="gpt-5.2",
    messages=[
        {"role": "system", "content": "You are a Python code generator. Output only raw Python code without Markdown formatting."},
        {"role": "user", "content": prompt}
    ]
)

exec(response.choices[0].message.content.strip())
