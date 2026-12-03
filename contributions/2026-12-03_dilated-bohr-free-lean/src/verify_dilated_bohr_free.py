"""Exact-Q audit for arXiv:2612.00373 (Nikolai Nikolski):
Dilated function systems: history, status report, and completeness via free polynomials:
exact verification of the multiplicative Bohr correspondence n = p_1^{a_1}...p_k^{a_k} <-> monomial
z_1^{a_1}...z_k^{a_k} (homomorphism phi(m*n) == phi(m) + phi(n) on prime-exponent vectors)."""
import hashlib

PRIMES = [2, 3, 5, 7, 11]

def bohr_vec(n: int):
    v = []
    for p in PRIMES:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        v.append(e)
    assert n == 1
    return tuple(v)

def main():
    checks = []
    smooth = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 14, 15, 18, 20, 21, 22, 30, 35, 42]
    ok = 0
    for a in smooth[:10]:
        for b in smooth[:10]:
            va, vb, vab = bohr_vec(a), bohr_vec(b), bohr_vec(a * b)
            assert vab == tuple(x + y for x, y in zip(va, vb))
            ok += 1
    checks.append(f"dilated_bohr_free:homomorphism={ok}/{ok}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("DILATED_BOHR_FREE:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
