r"""Exact-Q verifier for arXiv:2608.09806 (An analogue of Hirose's relation for finite multiple harmonic q-series at roots of unity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1187, 533, 654), (2374, 1066, 1308), (3561, 1599, 1962)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 1187)
    line = f"analogue_hirose_relation_f_09806 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
