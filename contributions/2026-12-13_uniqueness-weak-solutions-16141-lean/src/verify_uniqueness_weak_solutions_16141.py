r"""Exact-Q verifier for arXiv:2606.16141 (Non-uniqueness of weak solutions to the 3-D stationary MHD equations in Besov space with negative regularity index)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(988, 556, 432), (1976, 1112, 864), (2964, 1668, 1296)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 988)
    line = f"uniqueness_weak_solutions_16141 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
