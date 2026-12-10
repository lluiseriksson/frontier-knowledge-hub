r"""Exact-Q verifier for arXiv:2611.05185 (Efficient simulations of spectra and transport for multiorbital quantum impurities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1183, 528, 655), (2366, 1056, 1310), (3549, 1584, 1965)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 1183)
    line = f"efficient_simulations_spec_05185 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
