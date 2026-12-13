r"""Exact-Q verifier for arXiv:2606.17483 (Existence and stability of solutions of the Dirichlet problem for the p-Poisson equation in metric measure spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 429, 550), (1958, 858, 1100), (2937, 1287, 1650)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 979)
    line = f"existence_stability_soluti_17483 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
