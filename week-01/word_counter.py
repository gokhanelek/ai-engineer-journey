def word_frequencies(text):
    words = text.lower().split()
    frequencies = {}
    for word in words:
        frequencies[word] = frequencies.get(word, 0) + 1
    return frequencies

def top_n_words(frequencies, n):
    sorted_words = sorted(frequencies.items(), key=lambda item: item[1], reverse=True)
    return sorted_words[:n]

assert word_frequencies("hello world hello") == {'hello': 2, 'world': 1}
assert word_frequencies("Python is great and Python is fun") == {'python': 2, 'is': 2, 'great': 1, 'and': 1, 'fun': 1}
assert word_frequencies("") == {}
assert top_n_words({'hello': 2, 'world': 1}, 1) == [('hello', 2)]
assert top_n_words({'hello': 2, 'world': 1}, 2) == [('hello', 2), ('world', 1)]

print("All tests passed!")