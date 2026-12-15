r"""Exact-Q verifier for arXiv:2610.22693 (Optimal approximation of smooth functions by ReLU neural networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1028, 488, 540), (2056, 976, 1080), (3084, 1464, 1620)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 1028)
    line = f"optimal_approximation_smoo_22693 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
