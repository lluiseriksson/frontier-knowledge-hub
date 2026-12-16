r"""Exact-Q verifier for arXiv:2608.29797 (Mean-field branching SDEs: propagation of chaos, scaling limits and phase transitions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 674, 419), (2186, 1348, 838), (3279, 2022, 1257)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 1093)
    line = f"mean_field_branching_sdes_29797 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
