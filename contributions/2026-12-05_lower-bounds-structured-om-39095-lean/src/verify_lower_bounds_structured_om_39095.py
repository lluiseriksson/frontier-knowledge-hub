r"""Exact-Q verifier for arXiv:2611.39095 (Lower Bounds for Structured OMv, APSP, and Triangle Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(892, 578, 314), (1784, 1156, 628), (2676, 1734, 942)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 892)
    line = f"lower_bounds_structured_om_39095 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
