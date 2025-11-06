from Crypto.Util.number import getPrime, bytes_to_long, long_to_bytes
from math import gcd, lcm

def rsa(m:bytes, pb:int = 1024, qb:int = 1024, e:int = 65537):
    """
    input(m, p, q, e)
    return p, q, n, e, c, d
    """

    while True:
        p, q = getPrime(pb), getPrime(qb)
        if gcd(e, (p - 1) * (q - 1)) == 1:
            n = p * q
            break
    m = bytes_to_long(m.encode("utf-8"))
    if m >= n:
        raise ValueError("Too big Messages or Too small N")
    c = pow(m, e, n)
    d = pow(e, -1, (p - 1) * (q - 1))

    return p, q, n, e, c, d

def rsa_dec(c:int, d:int, n:int):
    """
    input(c, d, n)
    return m
    """
    return long_to_bytes(pow(c, d, n)).decode()

def Schmidt_Samoa(m:bytes, pb:int = 1024, qb:int = 1024):
    """
    input(m, p, q)
    return p, q, n, c, d
    """
    p, q = getPrime(pb), getPrime(qb)
    n = (p * p) * q
    m = bytes_to_long(m.encode("utf-8"))
    if m >= n:
        raise ValueError("Too big Messages or Too small N")
    c = pow(m, n, n)
    d = pow(n, -1, lcm(p - 1, q - 1))

    return p, q, n, c, d

def Schmidt_Samoa_dec(c:int, d:int, p:int, q:int):
    """
    input(c, d, p, q)
    return m
    """
    return long_to_bytes(pow(c, d, p * q)).decode()
