from services.gemini_service import rewrite_message

message = """
i have completed the task ,
just wanted to know that toms installation is completed
so that i can start with Tbapi installation
"""

result = rewrite_message(message, "Professional")

print("\n===== AI OUTPUT =====\n")
print(result)