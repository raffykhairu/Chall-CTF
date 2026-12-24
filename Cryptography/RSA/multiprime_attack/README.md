## Multiprime Attack

Multiprime attack adalah teknik pemulihan private exponent $d$ dan plaintext $m$ ketika modulus $N$ dibentuk dari lebih dari 2 faktor prima ($k > 2$):

$$N = p_1 \times p_2 \times \dots \times p_k$$

RSA standar menggunakan dua prima berbeda dan menghitung $\phi(N) = (p-1)(q-1)$. Pada Multiprime RSA:

* Jika semua faktor prima unik (berbeda):
  $$\phi(N) = (p_1 - 1) \times (p_2 - 1) \times \dots \times (p_k - 1)$$
* Rumus umum (jika ada faktor prima berulang/berpangkat, misal $N = p^2 \times q \times r$):
  $$\phi(N) = \prod p_i^{k_i - 1}(p_i - 1)$$
  (dimana $k_i$ adalah jumlah kemunculan faktor prima $p_i$).

Setelah mendapatkan nilai $\phi(N)$, kita bisa mencari private exponent $d$ dan mendekripsi ciphertext $c$ dengan rumus RSA biasa:

$$d = e^{-1} \pmod{\phi(N)}$$
$$m = c^d \pmod{N}$$

### Cara Kerja & Celah Multiprime RSA

Secara konsep, Multiprime RSA tetap bisa aman jika semua bilangan prima berukuran besar, berbeda satu sama lain, dan menggunakan *padding* yang aman. Di soal CTF, serangan ini biasanya memanfaatkan salah satu celah parameter berikut:

* Bilangan prima berukuran kecil: Salah satu atau beberapa faktor primanya terlalu kecil (sekitar 40–60 bit), sehingga dapat ditemukan cepat menggunakan *trial division*, Pollard's rho, atau ECM.
* Ukuran faktor tidak seimbang: Salah satu faktor prima jauh lebih kecil daripada faktor lainnya pada modulus besar. Metode ECM (Elliptic Curve Method) sangat efektif di sini karena waktu komputasinya bergantung pada ukuran faktor prima terkecil, bukan ukuran $N$.
* Faktor prima berulang (berpangkat): Satu faktor prima digunakan lebih dari sekali dalam satu modulus (misal $N = p^2 \times q \times r$). Menggunakan rumus $(p-1)$ biasa akan gagal, maka harus menggunakan rumus $\phi(p^k) = p^{k-1}(p-1)$.
* Nilai $p_i - 1$ atau $p_i + 1$ bersifat *smooth*: Jika $p_i - 1$ *smooth* (hanya punya faktor prima kecil), gunakan Pollard's $p - 1$. Jika $p_i + 1$ yang *smooth*, gunakan Williams' $p + 1$.

### Contoh Solver (SageMath)
```python
from collections import Counter

N = ...
e = 65537
c = ...

primes = ecm.factor(N)

phi = 1
for p, k in Counter(primes).items():
    phi *= (p^(k - 1)) * (p - 1)

d = inverse_mod(e, phi)
m = int(power_mod(c, d, N))

print(m.to_bytes((m.bit_length() + 7) // 8, 'big').decode())
```