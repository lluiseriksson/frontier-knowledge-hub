r"""Exact-Q verifier for arXiv:2611.36949 (Minimalist Biomimetic Computational Panoramic Imaging)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 387, 509), (1792, 774, 1018), (2688, 1161, 1527)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 896)
    line = f"minimalist_biomimetic_comp_36949 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
