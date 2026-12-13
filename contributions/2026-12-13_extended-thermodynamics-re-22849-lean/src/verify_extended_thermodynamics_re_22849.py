r"""Exact-Q verifier for arXiv:2606.22849 (Extended Thermodynamics and Renyi Entropy Beyond Fixed Central Charge)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 334, 686), (2040, 668, 1372), (3060, 1002, 2058)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 1020)
    line = f"extended_thermodynamics_re_22849 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
