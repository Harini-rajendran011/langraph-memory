# tools.py
import wikipedia

# Calculator tool
def calculate(expression):
    try:
        # Warning: eval used safely here
        result = eval(expression, {"__builtins__": None}, {})
        return f"Result: {result}"
    except Exception as e:
        return f"Invalid expression: {e}"

# Wikipedia tool
def wiki_search(query):
    try:
        summary = wikipedia.summary(query, sentences=2)
        return f"Wikipedia summary for '{query}': {summary}"
    except wikipedia.exceptions.DisambiguationError as e:
        return f"Multiple options found for '{query}': {e.options[:5]}"
    except wikipedia.exceptions.PageError:
        return f"No page found for '{query}'"
    except Exception as e:
        return f"Error fetching Wikipedia info: {e}"
