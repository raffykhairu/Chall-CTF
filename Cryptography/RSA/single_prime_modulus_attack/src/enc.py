from Crypto.Util.number import *

flag = b"CTF{wh0_n33ds_q_wh3n_y0u_h4v3_p}"
m = bytes_to_long(flag)

n = getPrime(1024)
e = 65537
c = pow(m, e, n)

with open("output.txt", "w") as f:
    f.write(f"N = {n}\n")
    f.write(f"e = {e}\n")
    f.write(f"c = {c}\n")