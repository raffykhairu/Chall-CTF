from Crypto.Util.number import *

flag = b"CTF{REDACTED}"
m = bytes_to_long(flag)

n = getPrime(1024)
e = 65537
c = pow(m, e, n)

with open("output.txt", "w") as f:
    f.write(f"N = {n}\n")
    f.write(f"e = {e}\n")
    f.write(f"c = {c}\n")