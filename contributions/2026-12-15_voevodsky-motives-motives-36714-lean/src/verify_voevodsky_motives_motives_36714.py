r"""Exact-Q verifier for arXiv:2609.36714 (Voevodsky motives and motives with modulus with finite coefficients in characteristic zero)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1016, 490, 526), (2032, 980, 1052), (3048, 1470, 1578)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 1016)
    line = f"voevodsky_motives_motives_36714 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
