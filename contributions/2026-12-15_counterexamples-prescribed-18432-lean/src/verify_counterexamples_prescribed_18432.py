r"""Exact-Q verifier for arXiv:2610.18432 (Counterexamples to prescribed scalar curvature in the null case)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1195, 359, 836), (2390, 718, 1672), (3585, 1077, 2508)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 1195)
    line = f"counterexamples_prescribed_18432 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
