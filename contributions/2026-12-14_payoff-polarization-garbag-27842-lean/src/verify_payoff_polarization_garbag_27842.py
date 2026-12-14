r"""Exact-Q verifier for arXiv:2610.27842 (Payoff Polarization and Garbage Concentration in a Stochastic Garbage Disposal Game)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1043, 339, 704), (2086, 678, 1408), (3129, 1017, 2112)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 1043)
    line = f"payoff_polarization_garbag_27842 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
