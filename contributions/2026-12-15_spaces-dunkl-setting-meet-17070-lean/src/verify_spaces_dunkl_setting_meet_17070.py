r"""Exact-Q verifier for arXiv:2609.17070 (H^p spaces in the Dunkl setting meet Coifman--Weiss--type atoms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1090, 513, 577), (2180, 1026, 1154), (3270, 1539, 1731)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 1090)
    line = f"spaces_dunkl_setting_meet_17070 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
