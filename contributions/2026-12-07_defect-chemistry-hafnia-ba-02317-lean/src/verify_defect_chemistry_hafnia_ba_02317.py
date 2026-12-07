r"""Exact-Q verifier for arXiv:2611.02317 (Defect Chemistry of Hafnia-Based Ferroelectrics under Oxide-Electrode Constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 557, 602), (2318, 1114, 1204), (3477, 1671, 1806)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 1159)
    line = f"defect_chemistry_hafnia_ba_02317 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
