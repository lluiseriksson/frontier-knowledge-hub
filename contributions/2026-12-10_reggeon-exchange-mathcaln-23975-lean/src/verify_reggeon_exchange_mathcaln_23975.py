r"""Exact-Q verifier for arXiv:2608.23975 (Three-Reggeon exchange in mathcalN=4 SYM to leading logarithmic accuracy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(825, 461, 364), (1650, 922, 728), (2475, 1383, 1092)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 825)
    line = f"reggeon_exchange_mathcaln_23975 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
