class StringUtils:
    def reverse(self, text):
        return text[::-1]

    def is_palindrome(self, text):
        cleaned = "".join(
            c.lower() for c in text if c.isalnum()
        )
        return cleaned == cleaned[::-1]

    def count_words(self, text):
        return len(text.split())

    def count_character(self, text, char):
        return text.count(char)
