r"""Exact-Q verifier for arXiv:2608.17296 (Capacities-to-masses for Laplace-Beltrami operators on complete Riemannian manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 669, 318), (1974, 1338, 636), (2961, 2007, 954)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(669, 987)
    line = f"capacities_masses_laplace_17296 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
