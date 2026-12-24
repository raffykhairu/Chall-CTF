from Crypto.Util.number import getPrime, bytes_to_long

flag = b"CTF{REDACTED}"
m = bytes_to_long(flag)

p = getPrime(512)
q = getPrime(512)
n = p * q
e = 3

assert pow(m, e) < n

c = pow(m, e, n)

with open("output.txt", "w") as f:
    f.write(f"N = {n}\n")
    f.write(f"e = {e}\n")
    f.write(f"c = {c}\n")