STATIC_PROMPT = (
    "You are an expert Python code reviewer. Analyze the following pylint JSON issues and "
    "suggest concise fixes or improvements, including refactored code where needed.\n\n"
    "Issues:\n{issues_json}\n\n"
    "Respond with: 1) Explanation of each issue, 2) Suggested code snippet to fix it."
)

REFRACTOR_PROMPT = (
    "You are an expert code refactoring assistant. Given this Python function:\n\n"
    "{code_snippet}\n\n"
    "Suggest an improved, more modular version with docstrings and best practices."
)
