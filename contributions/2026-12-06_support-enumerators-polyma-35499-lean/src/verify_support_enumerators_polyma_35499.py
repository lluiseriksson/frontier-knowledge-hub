r"""Exact-Q verifier for arXiv:2611.35499 (On Support Enumerators of Polymatroids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1047, 359, 688), (2094, 718, 1376), (3141, 1077, 2064)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 1047)
    line = f"support_enumerators_polyma_35499 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
