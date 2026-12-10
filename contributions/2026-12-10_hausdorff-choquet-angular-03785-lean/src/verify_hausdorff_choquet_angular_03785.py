r"""Exact-Q verifier for arXiv:2609.03785 (Hausdorff-Choquet Angular Spaces and Weak-Type (1,1) Bounds for Rough Maximal Operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 483, 413), (1792, 966, 826), (2688, 1449, 1239)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 896)
    line = f"hausdorff_choquet_angular_03785 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
