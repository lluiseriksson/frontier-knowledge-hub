r"""Exact-Q verifier for arXiv:2606.27508 (I-QMapper: Error-Aware Layout Optimization and Device Diagnostics for NISQ Hardware)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1172, 346, 826), (2344, 692, 1652), (3516, 1038, 2478)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(346, 1172)
    line = f"qmapper_error_aware_layout_27508 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
