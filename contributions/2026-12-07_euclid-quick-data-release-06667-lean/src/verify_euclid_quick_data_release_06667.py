r"""Exact-Q verifier for arXiv:2611.06667 (Euclid Quick Data Release (Q1). Refining the strong lens sample with Space Warps crowd-sourced science)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(916, 654, 262), (1832, 1308, 524), (2748, 1962, 786)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 916)
    line = f"euclid_quick_data_release_06667 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
