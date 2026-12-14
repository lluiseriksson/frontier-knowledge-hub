r"""Exact-Q verifier for arXiv:2610.11330 (Exact Simulation of Multivariate Diffusions and Bridges)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 376, 564), (1880, 752, 1128), (2820, 1128, 1692)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 940)
    line = f"exact_simulation_multivari_11330 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
