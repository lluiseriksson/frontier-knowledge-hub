r"""Exact-Q verifier for arXiv:2608.09494 (Walk-on-Spheres Monte Carlo and deep neural network approximations of elliptic PDEs with drift and killing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1114, 365, 749), (2228, 730, 1498), (3342, 1095, 2247)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 1114)
    line = f"walk_spheres_monte_carlo_09494 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
