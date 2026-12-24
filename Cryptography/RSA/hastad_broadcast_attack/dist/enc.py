from Crypto.Util.number import bytes_to_long, getPrime

flag = b"CTF{s4m3_m3ss4g3_s3nt_t0_e_p30pl3}"
m = bytes_to_long(flag)
e = 3

with open("output.txt", "w") as f:
    for i in range(e):
        p = getPrime(1024)
        q = getPrime(1024)
        n = p * q
        c = pow(m, e, n)
        
        f.write(f"n{i+1} = {n}\n")
        f.write(f"c{i+1} = {c}\n")
        f.write("\n")