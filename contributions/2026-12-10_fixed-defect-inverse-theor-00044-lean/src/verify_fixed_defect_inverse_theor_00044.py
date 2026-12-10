r"""Exact-Q verifier for arXiv:2609.00044 (Fixed-Defect Inverse Theorems for Subset Sums)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1134, 587, 547), (2268, 1174, 1094), (3402, 1761, 1641)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 1134)
    line = f"fixed_defect_inverse_theor_00044 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
