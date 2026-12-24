import math
from collections import Counter
from Crypto.Util.number import getPrime, bytes_to_long

flag = b"CTF{m0r3_pr1m3s_m0r3_pr0bl3ms_f0r_n}"
m = bytes_to_long(flag)

prime_size = 64
e = 65537

while True:
    p_repeat = getPrime(prime_size)
    other_primes = [getPrime(prime_size) for _ in range(14)]
    
    primes = [p_repeat, p_repeat] + other_primes
    
    n = math.prod(primes)
    
    phi = 1
    for p, k in Counter(primes).items():
        phi *= (p ** (k - 1)) * (p - 1)
    
    if m < n and math.gcd(e, phi) == 1:
        break

c = pow(m, e, n)

with open("output.txt", "w") as f:
    f.write(f"N = {n}\n")
    f.write(f"e = {e}\n")
    f.write(f"c = {c}\n")
