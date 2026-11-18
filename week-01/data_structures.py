import json


def word_count(text):
    words = text.lower().split()
    word_freq = {}
    for word in words:
        word_freq[word] = word_freq.get(word, 0) + 1
    return word_freq


def unique_tags(notes):
    words = set()
    for note in notes:
        words = note.get("tags", [])
        words.update(words)

    return words


def min_max(nums):
    if not nums:
        raise ValueError("The list is empty.")
    return (min(nums), max(nums))


def safe_int(value, default=0):
    try:
        return int(value)
    except ValueError:
        return default


def load_json(filename):
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            data = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []
    return data


def save_json(data, filename):
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4, ensure_ascii=False)


assert word_count("Hello world! Hello everyone.") == {'hello': 2, 'world!': 1, 'everyone.': 1}
assert unique_tags([{"tags": ["py", "ai"]}, {"tags": ["ai"]}]) == {'py', 'ai'}
assert min_max([3, 1, 4, 1, 5, 9]) == (1, 9)
try:
    min_max([])
    assert False, "ValueError bekleniyordu"
except ValueError:
    pass

assert safe_int("42") == 42
assert safe_int("not a number", default=10) == 10
assert load_json("non_existent_file.json") == []
save_json([{"id": 1, "text": "Merhaba dünya"}], "test.json")
assert load_json("test.json") == [{"id": 1, "text": "Merhaba dünya"}]

print("All tests passed successfully.")