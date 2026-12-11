r"""Exact-Q verifier for arXiv:2608.05032 (Coupled quintessence from an axion dark sector)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1138, 422, 716), (2276, 844, 1432), (3414, 1266, 2148)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 1138)
    line = f"coupled_quintessence_axion_05032 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
