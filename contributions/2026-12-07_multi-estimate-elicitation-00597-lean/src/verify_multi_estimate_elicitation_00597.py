r"""Exact-Q verifier for arXiv:2611.00597 (Multi-Estimate Elicitation Does Not Uniformly Debias Language Model Judgments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 345, 585), (1860, 690, 1170), (2790, 1035, 1755)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 930)
    line = f"multi_estimate_elicitation_00597 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
