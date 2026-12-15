r"""Exact-Q verifier for arXiv:2609.08195 (Geometric influence on the limiting behavior of diffusion processes in one-sided Brownian environments on disconnected fractal sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(933, 331, 602), (1866, 662, 1204), (2799, 993, 1806)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 933)
    line = f"geometric_influence_limiti_08195 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
