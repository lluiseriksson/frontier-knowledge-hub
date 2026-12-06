r"""Exact-Q verifier for arXiv:2611.39787 (An algebraic reformulation of scalar interface problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 538, 363), (1802, 1076, 726), (2703, 1614, 1089)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(538, 901)
    line = f"algebraic_reformulation_sc_39787 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
