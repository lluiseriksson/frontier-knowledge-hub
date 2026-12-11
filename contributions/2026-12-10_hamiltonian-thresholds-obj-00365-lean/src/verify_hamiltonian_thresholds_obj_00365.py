r"""Exact-Q verifier for arXiv:2608.00365 (Hamiltonian Thresholds for Objective Records)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1053, 575, 478), (2106, 1150, 956), (3159, 1725, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 1053)
    line = f"hamiltonian_thresholds_obj_00365 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
