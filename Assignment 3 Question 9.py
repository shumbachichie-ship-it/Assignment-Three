import re

# I. Extract all email addresses from a text
def extract_emails(text):
    pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
    return re.findall(pattern, text)


# II. Validate a date in "YYYY-MM-DD" format
def validate_date(date_str):
    pattern = r"^\d{4}-(0[1-9]|1[0-2])-(0[1-9]|[12]\d|3[01])$"
    return bool(re.match(pattern, date_str))


# III. Replace all occurrences of a word with another word
def replace_word(text, old_word, new_word):
    pattern = rf"\b{old_word}\b"
    return re.sub(pattern, new_word, text)


# IV. Split a string by all non-alphanumeric characters
def split_by_non_alphanumeric(text):
    pattern = r"[^a-zA-Z0-9]+"
    return [token for token in re.split(pattern, text) if token]

sample_text = """
Contact us at support@example.com or admin123@mail.org.
You can also reach john.doe99@company.co.uk for help.
"""


print("I. Extracted Emails:", extract_emails(sample_text))

print("II. Validate Date '2025-09-17':", validate_date("2025-09-17"))
print("II. Validate Date '2025-13-40':", validate_date("2025-13-40"))

text = "Python is fun. I love Python because Python is powerful!"
print("III. Replaced Text:", replace_word(text, "Python", "Java"))

split_text = "Hello! This_is, a-test@string#2025."
print("IV. Split by Non-Alphanumeric:", split_by_non_alphanumeric(split_text))
