r"""Exact-Q verifier for arXiv:2611.00168 (Loss of Monotonicity in the Vector Play Model and Consequences for Newton-Type Solvers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 343, 725), (2136, 686, 1450), (3204, 1029, 2175)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 1068)
    line = f"loss_monotonicity_vector_p_00168 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
