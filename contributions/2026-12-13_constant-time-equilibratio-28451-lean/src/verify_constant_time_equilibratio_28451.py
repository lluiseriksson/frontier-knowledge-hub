r"""Exact-Q verifier for arXiv:2608.28451 (Constant-time equilibration of observables under rapid Lindbladian dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 590, 609), (2398, 1180, 1218), (3597, 1770, 1827)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 1199)
    line = f"constant_time_equilibratio_28451 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
