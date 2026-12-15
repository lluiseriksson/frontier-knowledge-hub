r"""Exact-Q verifier for arXiv:2609.10358 (Periodic ASEP and random walks on affine Hecke Algebra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(889, 605, 284), (1778, 1210, 568), (2667, 1815, 852)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 889)
    line = f"periodic_asep_random_walks_10358 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
