import doctest


def encrypt_vigenere(plaintext, keyword):
    """
    >>> encrypt_vigenere("PYTHON", "A")
    'PYTHON'
    >>> encrypt_vigenere("python", "a")
    'python'
    >>> encrypt_vigenere("ATTACKATDAWN", "LEMON")
    'LXFOPVEFRNHR'
    """
    ciphertext = ""
    keyword = keyword.upper()

    for i, char in enumerate(plaintext):
        if char.isalpha():
            key_char = keyword[i % len(keyword)]
            shift = ord(key_char) - ord('A')
            if char.isupper():
                base = ord("A")
                new_char = chr((ord(char) - base + shift) % 26 + base)
            else:
                base = ord("a")
                new_char = chr((ord(char) - base + shift) % 26 + base)
            ciphertext += new_char
        else:
            ciphertext += char

    return ciphertext


def decrypt_vigenere(ciphertext, keyword):
    """
    >>> decrypt_vigenere("PYTHON", "A")
    'PYTHON'
    >>> decrypt_vigenere("python", "a")
    'python'
    >>> decrypt_vigenere("LXFOPVEFRNHR", "LEMON")
    'ATTACKATDAWN'
    """
    plaintext = ""
    keyword = keyword.upper()
    for i, char in enumerate(ciphertext):
        if char.isalpha():
            key_char = keyword[i % len(keyword)]
            shift = ord(key_char) - ord('A')
            if char.isupper():
                base = ord("A")
                new_char = chr((ord(char) - base - shift) % 26 + base)
            else:
                base = ord("a")
                new_char = chr((ord(char) - base - shift) % 26 + base)
            plaintext += new_char
        else:
            plaintext += char
    return plaintext