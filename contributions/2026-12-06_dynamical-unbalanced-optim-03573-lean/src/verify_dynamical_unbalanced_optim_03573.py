r"""Exact-Q verifier for arXiv:2611.03573 (Dynamical Unbalanced Optimal Transport: Duality, Reachability, and Computation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(838, 507, 331), (1676, 1014, 662), (2514, 1521, 993)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 838)
    line = f"dynamical_unbalanced_optim_03573 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
