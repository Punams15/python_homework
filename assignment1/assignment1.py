# Write your code here.

# Write your code here.

def hello():
    return "Hello!"

def greet(name):
    return f"Hello, {name}!"

def calc(a, b, operation="multiply"):
    try:
        if operation == "add":
            return a + b
        elif operation == "subtract":
            return a - b
        elif operation == "multiply":
            return a * b
        elif operation == "divide":
            if b == 0:
                return "You can't divide by 0!"
            return a / b
        elif operation == "modulo":
            return a % b
    except:
        return "You can't multiply those values!"

def data_type_conversion(value, type_str):
    try:
        if type_str == "int":
            return int(value)
        if type_str == "float":
            return float(value)
        if type_str == "str":
            return str(value)
    except:
        return f"You can't convert {value} into a {type_str}."

# FIXED: now uses *args as required
def grade(*args):
    try:
        avg = sum(args) / len(args)
    except:
        return "Invalid data was provided."

    if avg >= 90:
        return "A"
    elif avg >= 80:
        return "B"
    elif avg >= 70:
        return "C"
    elif avg >= 60:
        return "D"
    else:
        return "F"

# FIXED: must use a for loop
def repeat(text, n):
    result = ""
    for _ in range(n):
        result += text
    return result

def student_scores(operation, **kwargs):
    if operation == "mean":
        return sum(kwargs.values()) / len(kwargs)
    if operation == "best":
        return max(kwargs, key=kwargs.get)

# FIXED: updated small words list + always capitalize first & last
def titleize(text):
    small_words = {"a", "on", "an", "the", "of", "and", "is", "in"}
    words = text.split()
    result = []

    for i, w in enumerate(words):
        # Always capitalize first and last words
        if i == 0 or i == len(words) - 1:
            result.append(w.capitalize())
        elif w not in small_words:
            result.append(w.capitalize())
        else:
            result.append(w)

    return " ".join(result)

def hangman(word, guess):
    result = ""
    for char in word:
        if char in guess:
            result += char
        else:
            result += "_"
    return result

def pig_latin(word):
    vowels = "aeiou"

    def convert(w):
        # starts with vowel
        if w[0] in vowels:
            return w + "ay"

        # starts with "qu"
        if w.startswith("qu"):
            return w[2:] + "quay"

        # consonant + "qu"
        if len(w) > 2 and w[1:3] == "qu":
            return w[3:] + w[:3] + "ay"

        # general consonant cluster
        i = 0
        while i < len(w) and w[i] not in vowels:
            i += 1
        return w[i:] + w[:i] + "ay"

    return " ".join(convert(w) for w in word.split())





