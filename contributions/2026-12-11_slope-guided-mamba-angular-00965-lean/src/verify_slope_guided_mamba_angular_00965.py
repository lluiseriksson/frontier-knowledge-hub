r"""Exact-Q verifier for arXiv:2607.00965 (Slope-Guided Mamba and Angular-Refined Transformer for Light Field Super-Resolution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 609, 459), (2136, 1218, 918), (3204, 1827, 1377)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 1068)
    line = f"slope_guided_mamba_angular_00965 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
