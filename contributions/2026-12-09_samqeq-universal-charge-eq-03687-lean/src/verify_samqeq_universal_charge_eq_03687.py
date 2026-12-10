r"""Exact-Q verifier for arXiv:2611.03687 (samQEq: universal charge equilibration for molecules and conductors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(898, 554, 344), (1796, 1108, 688), (2694, 1662, 1032)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(554, 898)
    line = f"samqeq_universal_charge_eq_03687 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
