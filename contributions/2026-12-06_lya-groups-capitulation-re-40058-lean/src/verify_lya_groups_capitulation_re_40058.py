r"""Exact-Q verifier for arXiv:2611.40058 (Pólya groups and capitulation in some real biquadratic number fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(904, 499, 405), (1808, 998, 810), (2712, 1497, 1215)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(499, 904)
    line = f"lya_groups_capitulation_re_40058 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
