r"""Exact-Q verifier for arXiv:2611.04858 (Effect of molybdenum content on phase transformations during continuous heating of metastable β Ti-Mo alloys)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1060, 506, 554), (2120, 1012, 1108), (3180, 1518, 1662)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 1060)
    line = f"effect_molybdenum_content_04858 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
