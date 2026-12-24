import random
import math
from Crypto.Util.number import isPrime, bytes_to_long, getPrime

def next_prime(x):
    if x % 2 == 0:
        x += 1
    while not isPrime(x):
        x += 2
    return x
        
flag = b"CTF{n3xt_pr1m3_1s_t00_cl0s3_t0_p}"
m = bytes_to_long(flag)
e = 65537

while True:
    p = getPrime(512)
    q = next_prime(p + random.randint(37**3, 82**6))
    n = p * q
    phi = (p -1) * (q -1)
    
    if m < n and p != q and math.gcd(e, phi) == 1:
        break
    
c = pow(m, e, n)

with open("output.txt", "w") as f:
    f.write(f"N = {n}\n")
    f.write(f"e = {e}\n")
    f.write(f"c = {c}\n")