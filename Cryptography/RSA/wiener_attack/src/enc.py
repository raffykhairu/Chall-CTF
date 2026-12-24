from Crypto.Util.number import getPrime, bytes_to_long, inverse
import random
import math

flag = b"CTF{sm4ll_pr1v4t3_exp0n3nt_l34k3d}"
m = bytes_to_long(flag)

p = getPrime(1024)
q = getPrime(1024)
n = p * q
phi = (p -1) * (q -1)

while True:
    d = random.getrandbits(256)
    if math.gcd(d, phi) == 1:
        e = inverse(d, phi)
        if e.bit_length() == n.bit_length():
            break
    
c = pow(m, e, n)

with open("output.txt", "w") as file:
    file.write(f"N = {n}\n")
    file.write(f"e = {e}\n")
    file.write(f"c = {c}\n")