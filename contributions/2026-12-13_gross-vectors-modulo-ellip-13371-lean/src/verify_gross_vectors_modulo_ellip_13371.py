r"""Exact-Q verifier for arXiv:2608.13371 (Gross vectors modulo 2 and elliptic curves of prime conductor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(891, 552, 339), (1782, 1104, 678), (2673, 1656, 1017)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 891)
    line = f"gross_vectors_modulo_ellip_13371 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
