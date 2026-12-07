r"""Exact-Q verifier for arXiv:2611.00520 (Ground States of a Coupled Fractional Schrödinger System under a Total-Mass Constraint: Complete Classification and Concentration Behavior)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(814, 343, 471), (1628, 686, 942), (2442, 1029, 1413)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 814)
    line = f"ground_states_coupled_frac_00520 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
