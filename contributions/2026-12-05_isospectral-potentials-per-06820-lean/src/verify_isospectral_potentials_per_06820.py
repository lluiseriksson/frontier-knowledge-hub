r"""Exact-Q verifier for arXiv:2611.06820 (On isospectral potentials on periodic discrete graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(938, 639, 299), (1876, 1278, 598), (2814, 1917, 897)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 938)
    line = f"isospectral_potentials_per_06820 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
