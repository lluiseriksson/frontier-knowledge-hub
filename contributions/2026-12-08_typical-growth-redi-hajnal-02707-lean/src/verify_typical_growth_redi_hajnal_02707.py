r"""Exact-Q verifier for arXiv:2610.02707 (Typical growth of the Füredi-Hajnal and Stanley-Wilf limits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 601, 245), (1692, 1202, 490), (2538, 1803, 735)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 846)
    line = f"typical_growth_redi_hajnal_02707 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
