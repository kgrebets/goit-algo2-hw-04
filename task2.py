class TrieNode:
    def __init__(self):
        self.children = {}
        self.value = None

class Trie:
    def __init__(self):
        self.root = TrieNode()
        self.size = 0

    def put(self, key, value=None):
        if not isinstance(key, str) or not key:
            raise TypeError(f"Illegal argument for put: key = {key} must be a non-empty string")

        current = self.root
        for char in key:
            if char not in current.children:
                current.children[char] = TrieNode()
            current = current.children[char]
        if current.value is None:
            self.size += 1
        current.value = value   

    def _collect(self, node, path, result):
        if node.value is not None:
            result.append(''.join(path))
        for char, next_node in node.children.items():
            path.append(char)
            self._collect(next_node, path, result)
            path.pop()


class Homework(Trie):
    def __init__(self):
        super().__init__()
        
        # оскільки метод count_words_with_suffix потребує суфіксів а наше дерево працює з префіксами тоді побудуємо друге дерево для реверсованих слів
        self.reverse_root = TrieNode()  

    def put(self, key, value=None):
        # додаємо в "нормальне" Trie
        super().put(key, value)

        # додаємо у "реверсне" Trie
        current = self.reverse_root
        
        for char in reversed(key):
            if char not in current.children:
                current.children[char] = TrieNode()
            current = current.children[char]
        current.value = value

    def count_words_with_suffix(self, pattern) -> int:
        current = self.reverse_root
        for char in reversed(pattern):
            if char not in current.children:
                return 0
            current = current.children[char]

        # DFS збір слів нижче знайденого вузла current
        result = []
        self._collect(current, list(reversed(pattern)), result)
        return len(result)
        

    def has_prefix(self, prefix) -> bool:
        current = self.root
        for char in prefix:
            if char not in current.children:
                return False
            current = current.children[char]
        return True

if __name__ == "__main__":
    trie = Homework()
    words = ["apple", "application", "banana", "cat"]
    for i, word in enumerate(words):
        trie.put(word, i)

    # Перевірка кількості слів, що закінчуються на заданий суфікс
    assert trie.count_words_with_suffix("e") == 1  # apple
    assert trie.count_words_with_suffix("ion") == 1  # application
    assert trie.count_words_with_suffix("a") == 1  # banana
    assert trie.count_words_with_suffix("at") == 1  # cat

    # Перевірка наявності префікса
    assert trie.has_prefix("app") == True  # apple, application
    assert trie.has_prefix("bat") == False
    assert trie.has_prefix("ban") == True  # banana
    assert trie.has_prefix("ca") == True  # cat
