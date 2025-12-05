def encrypt_caesar(plaintext):
    """
    >>> encrypt_caesar("PYTHON")
    'SBWKRQ'
    >>> encrypt_caesar("python")
    'sbwkrq'
    >>> encrypt_caesar("Python3.6")
    'Sbwkrq3.6'
    >>> encrypt_caesar("")
    ''
    """
    ciphertext = ""
    for char in plaintext:
        if char.isalpha():
            shift = 3
            if char.islower():
                base = ord('a')
                new_char = chr((ord(char) - base + shift) % 26 + base)
            else:
                base = ord('A')
                new_char = chr((ord(char) - base + shift) % 26 + base)
            ciphertext += new_char
        else:
            ciphertext += char
    return ciphertext


def decrypt_caesar(ciphertext):
    """
    >>> decrypt_caesar("SBWKRQ")
    'PYTHON'
    >>> decrypt_caesar("sbwkrq")
    'python'
    >>> decrypt_caesar("Sbwkrq3.6")
    'Python3.6'
    >>> decrypt_caesar("")
    ''
    """
    plaintext = ""
    for char in ciphertext:
        if char.isalpha():
            shift = 3
            if char.islower():
                base = ord('a')
                new_char = chr((ord(char) - base - shift) % 26 + base)
            else:
                base = ord('A')
                new_char = chr((ord(char) - base - shift) % 26 + base)
            plaintext += new_char
        else:
            plaintext += char
    return plaintext