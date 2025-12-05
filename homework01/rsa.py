import random

def is_prime(n):
    """
    >>> is_prime(2)
    True
    >>> is_prime(11)
    True
    >>> is_prime(8)
    False
    """
    if n == 2:
        return True
    if n < 2:
        return False
    delit = []
    for i in range (2, n):
        if n % i == 0:
            delit.append(i)

    if len(delit) == 0:
        return True
    else:
        return False



def gcd(a, b):
    """
    >>> gcd(12, 15)
    3
    >>> gcd(3, 7)
    1
    """
    delit_a = [1]
    for i in range(2, a):
        if a % i == 0:
            delit_a.append(i)
            if i != (a // i):
                delit_a.append(a // i)

    delit_a.sort(reverse=True)
    for i in delit_a:
        if b % i == 0:
            return i



def multiplicative_inverse(e, phi):
    """
    >>> multiplicative_inverse(7, 40)
    23
    """
    original_phi = phi
    x1, x2 = 0, 1
    y1, y2 = 1, 0

    while phi != 0:
        q = e // phi
        e, phi = phi, e % phi
        x1, x2 = x2 - q * x1, x1
        y1, y2 = y2 - q * y1, y1

    if x2 < 0:
        x2 += original_phi
    return x2



def generate_keypair(p, q):
    if not (is_prime(p) and is_prime(q)):
        raise ValueError('Both numbers must be prime.')
    elif p == q:
        raise ValueError('p and q cannot be equal')

    # n = pq
    n = p * q

    # phi = (p-1)(q-1)
    phi = (p - 1) * (q - 1)

    # Choose an integer e such that e and phi(n) are coprime
    e = random.randrange(1, phi)

    # Use Euclid's Algorithm to verify that e and phi(n) are comprime
    g = gcd(e, phi)
    while g != 1:
        e = random.randrange(1, phi)
        g = gcd(e, phi)

    # Use Extended Euclid's Algorithm to generate the private key
    d = multiplicative_inverse(e, phi)
    # Return public and private keypair
    # Public key is (e, n) and private key is (d, n)
    return ((e, n), (d, n))