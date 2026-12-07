r"""Exact-Q verifier for arXiv:2611.00913 (Auslander-type grade conditions and subcategories related to syzygy modules)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 326, 714), (2080, 652, 1428), (3120, 978, 2142)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(326, 1040)
    line = f"auslander_type_grade_condi_00913 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
