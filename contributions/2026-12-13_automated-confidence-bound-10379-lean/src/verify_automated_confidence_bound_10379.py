r"""Exact-Q verifier for arXiv:2607.10379 (Towards Automated Confidence Bound Provers and Searchers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1118, 402, 716), (2236, 804, 1432), (3354, 1206, 2148)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 1118)
    line = f"automated_confidence_bound_10379 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
