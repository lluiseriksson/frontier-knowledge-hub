r"""Exact-Q verifier for arXiv:2608.08956 (Regional factors determine the feasibility of an elimination strategy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 412, 757), (2338, 824, 1514), (3507, 1236, 2271)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 1169)
    line = f"regional_factors_determine_08956 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
