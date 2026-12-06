def clean_text(s):
    for sign in ["\n", "\t", ",", ";", ":", "-", "(", ")"]:
        s = s.replace(sign, " ")
    return s.strip()


def is_end(ch):
    return ch in ".!?"


def get_words(s):
    s = clean_text(s)
    n = 0
    word = False
    for ch in s:
        if ch == " ":
            word = False
        elif not word:
            word = True
            n += 1
    return n


def get_letters(s):
    s = clean_text(s)
    n = 0
    for ch in s:
        if ch != " " and not is_end(ch):
            n += 1
    return n


def get_sentences(s):
    n = 0
    for ch in s:
        if is_end(ch):
            n += 1
    return n


text = "Hello world. This is my text! Is it ok?"

words = get_words(text)
letters = get_letters(text)
sentences = get_sentences(text)

if words > 0:
    avg = letters / words
else:
    avg = 0

print("Words:", words)
print("Sentences:", sentences)
print("Average word length:", avg)