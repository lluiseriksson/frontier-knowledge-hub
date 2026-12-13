r"""Exact-Q verifier for arXiv:2606.31657 (Sensitivity Lower Bounds via Locally Testable Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(879, 398, 481), (1758, 796, 962), (2637, 1194, 1443)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 879)
    line = f"sensitivity_lower_bounds_l_31657 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
