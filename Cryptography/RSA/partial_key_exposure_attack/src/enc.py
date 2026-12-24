from Crypto.Util.number import getPrime, bytes_to_long
import math

flag = b"CTF{p4rt14l_k3y_r3c0v3ry_succ3ss}"
m = bytes_to_long(flag)
e = 65537

while True:
    p = getPrime(512)
    q = getPrime(512)
    n = p * q
    phi = (p - 1) * (q - 1)
    if p != q and m < n and math.gcd(e, phi) == 1:
        break

c = pow(m, e, n)

unknown_bits = 200
p_high = p >> unknown_bits

with open("output.txt", "w") as f:
    f.write(f"N = {n}\n")
    f.write(f"e = {e}\n")
    f.write(f"c = {c}\n")
    f.write(f"p_high = {p_high}\n")
    f.write(f"unknown_bits = {unknown_bits}\n")