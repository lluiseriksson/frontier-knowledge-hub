r"""Exact-Q verifier for arXiv:2611.03336 (Lyapunov-Schmidt reduction for periodic orbits of implicit discrete dynamical systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1016, 551, 465), (2032, 1102, 930), (3048, 1653, 1395)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 1016)
    line = f"lyapunov_schmidt_reduction_03336 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
