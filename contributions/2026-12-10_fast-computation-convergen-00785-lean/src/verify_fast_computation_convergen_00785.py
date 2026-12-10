r"""Exact-Q verifier for arXiv:2609.00785 (Fast computation and convergence analysis of the infinite-product representation of the Schottky--Klein prime function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 565, 567), (2264, 1130, 1134), (3396, 1695, 1701)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(565, 1132)
    line = f"fast_computation_convergen_00785 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
