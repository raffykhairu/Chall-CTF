import math
from Crypto.Util.number import getPrime, bytes_to_long

flag = b"CTF{n3v3r_r3us3_n_w1th_d1ff3r3nt_e}"
m = bytes_to_long(flag)

e1 = 65535
e2 = 65541

assert math.gcd(e1, e2) == 3, "Invalid Exponent"

while True:
    p = getPrime(512)
    q = getPrime(512)
    n = p * q
    phi = (p - 1) * (q - 1)

    if p != q and m < n and math.gcd(e1, phi) == 1 and math.gcd(e2, phi) == 1:
        break

c1 = pow(m, e1, n)
c2 = pow(m, e2, n)

with open("output.txt", "w") as f:
    f.write(f"N = {n}\n")
    f.write(f"e1 = {e1}\n")
    f.write(f"e2 = {e2}\n")
    f.write(f"c1 = {c1}\n")
    f.write(f"c2 = {c2}\n")
