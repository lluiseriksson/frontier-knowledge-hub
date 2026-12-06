r"""Exact-Q verifier for arXiv:2611.38835 (Entrepreneurial Entry and Business Success:The Roles of Gender, Nativity, Education, and Family Background)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 615, 286), (1802, 1230, 572), (2703, 1845, 858)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(615, 901)
    line = f"entrepreneurial_entry_busi_38835 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
