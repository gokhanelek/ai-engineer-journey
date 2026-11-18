def count_words(sentence):
    return len(sentence.split())


def get_even_numbers(numbers):
    return [number for number in numbers if number % 2 == 0]


def format_names(names):
    if not names:
        return ""
    if len(names) == 1:
        return names[0]
    return ", ".join(names[:-1]) + " and " + names[-1]


assert count_words("Hello world!") == 2
assert count_words("   ") == 0
assert get_even_numbers([1, 2, 3, 4, 5, 6]) == [2, 4, 6]
assert get_even_numbers([1, 3, 5]) == []
assert format_names(["Alice", "Bob", "Charlie"]) == "Alice, Bob and Charlie"
assert format_names(["Alice", "Bob"]) == "Alice and Bob"
assert format_names(["Alice"]) == "Alice"
assert format_names([]) == ""
print("All tests passed!")