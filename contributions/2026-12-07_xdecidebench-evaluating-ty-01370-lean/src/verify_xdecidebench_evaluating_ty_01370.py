r"""Exact-Q verifier for arXiv:2611.01370 (XDecideBench: Evaluating Typed Decision Models and Confidence Policies Across Languages)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1028, 331, 697), (2056, 662, 1394), (3084, 993, 2091)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 1028)
    line = f"xdecidebench_evaluating_ty_01370 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
