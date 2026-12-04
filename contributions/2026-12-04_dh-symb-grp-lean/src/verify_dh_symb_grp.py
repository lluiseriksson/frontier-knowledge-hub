"""Exact-Q verifier for arXiv:2612.06040 (Diffie-Hellman compositional symbolic key-agreement commutativity)."""
import hashlib
from fractions import Fraction

def main():
    # Exact modular Diffie-Hellman key agreement: (g^a mod p)^b mod p == (g^b mod p)^a mod p == g^(a*b) mod p
    cases = [(5, 23, 6, 15), (2, 101, 13, 29), (3, 97, 17, 41)]
    for g, p, a, b in cases:
        alice = pow(g, a, p)
        bob = pow(g, b, p)
        k_ab = pow(bob, a, p)
        k_ba = pow(alice, b, p)
        assert k_ab == k_ba == pow(g, a * b, p)
    # Also exact unreduced exponent identity (g^a)^b == (g^b)^a
    assert (2 ** 3) ** 5 == (2 ** 5) ** 3 == 2 ** 15
    r = Fraction(pow(5, 6 * 15, 23), 23)
    line = f"dh_symb_grp cases={len(cases)} key0_norm={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
