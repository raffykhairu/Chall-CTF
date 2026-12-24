## Low Public Exponent
---
Serangan ini terjadi ketika public exponent yang dipilih terlalu kecil dan pesan $(m)$ tidak dipadding dengan benar
### Mekanisme Kerentanan
Dalam enkripsi RSA standar:
$$c = m^e \pmod{N}$$
jika pesan(m) dan public exponent terlalu kecil sehingga nilai $m^e < N$, maka operasi modulo $(N)$ tidak akan pernah membungkus hasil pangkat tersebut, sehingga persamaannya berubah menjadi sekadar perhitungan exponent biasa:
$$c = m^e$$
karena nilai modulus $(N)$ tidak digunakan sama sekali dalam proses enkripsi ini, maka untuk mendapatkan plaintext $(m)$, attacker cukup menghitung akar pangkat ke-$e$ dari ciphertext $(c)$ tanpa perlu mencari private exponent dan fatorisasi $(N)$:
$$m = \sqrt[e]{c}$$

source:
- https://youtu.be/nrgGU2mUum4?si=5Fdw3l-4yyy9VNRE
- https://youtu.be/2QGDsDfNjWc?si=tWtVIumYyNSJplhq
- https://docs.xanhacks.xyz/crypto/rsa/05-small-exponent/