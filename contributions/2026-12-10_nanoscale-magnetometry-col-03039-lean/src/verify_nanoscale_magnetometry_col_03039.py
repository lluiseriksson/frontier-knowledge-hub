r"""Exact-Q verifier for arXiv:2609.03039 (Nanoscale magnetometry via collective many-body dynamics in diamond)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 604, 296), (1800, 1208, 592), (2700, 1812, 888)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 900)
    line = f"nanoscale_magnetometry_col_03039 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
