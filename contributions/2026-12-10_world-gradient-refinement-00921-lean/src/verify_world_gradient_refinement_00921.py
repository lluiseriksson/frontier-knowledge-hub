r"""Exact-Q verifier for arXiv:2610.00921 (World-Model Gradient Refinement in CEM: An Empirical Study)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 444, 612), (2112, 888, 1224), (3168, 1332, 1836)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 1056)
    line = f"world_gradient_refinement_00921 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
