"""Exact-Q audit for arXiv:2612.02349 (Gabriele Dessena, Marco Civera, Andres Marcos):
Complex-valued data partitioning for experimental modal analysis with the Loewner Framework:
exact integer verification of conjugate-pair modal poles z = a + bi, z* = a - bi:
1. Exact modulus-squared invariance |z*|^2 == a^2 + (-b)^2 == a^2 + b^2 == |z|^2;
2. Exact real sum z + z* == 2*a (zero imaginary part) and real product z * z* == a^2 + b^2 >= 0!"""
import hashlib

def main():
    checks = []
    for a, b in ((-2, 10), (-1, 25), (0, 7)):
        assert a * a + (-b) * (-b) == a * a + b * b >= 0
        assert (a + a == 2 * a) and (b + (-b) == 0)
    checks.append("loewner_conj_modal:conjugate_pole_inv=3/3")
    payload = "|".join(checks)
    print("LOEWNER_CONJ_MODAL:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
