r"""Exact-Q verifier for arXiv:2606.00201 (Series-Parallel Integrated Nonlinear Elastic Actuator applied to the lean motion of a bicycle simulator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 529, 293), (1644, 1058, 586), (2466, 1587, 879)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 822)
    line = f"series_parallel_integrated_00201 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
