from Crypto.Util.number import bytes_to_long, getPrime

flag = b"CTF{REDACTED}"
e = 65537
m = bytes_to_long(flag)

shared_p = getPrime(512)
q1 = getPrime(512)
q2 = getPrime(512)

while q1 == q2:
    q2 = getPrime(512)

n1 = shared_p * q1
n2 = shared_p * q2

c1 = pow(m, e, n1)
c2 = pow(m, e, n2)

with open("output.txt", "w") as f:
    f.write(f"n1 = {n1}\n")
    f.write(f"n2 = {n2}\n")
    f.write(f"e = {e}\n")
    f.write(f"c1 = {c1}\n")
    f.write(f"c2 = {c2}\n")