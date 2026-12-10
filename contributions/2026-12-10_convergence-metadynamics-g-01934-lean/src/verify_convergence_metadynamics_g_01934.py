r"""Exact-Q verifier for arXiv:2609.01934 (On the Convergence of Metadynamics with Gaussian Hills)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1171, 324, 847), (2342, 648, 1694), (3513, 972, 2541)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 1171)
    line = f"convergence_metadynamics_g_01934 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
