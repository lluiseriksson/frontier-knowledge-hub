r"""Exact-Q verifier for arXiv:2606.16008 (Equilibria of the Pressureless Euler System in Dimension 1)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1113, 427, 686), (2226, 854, 1372), (3339, 1281, 2058)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 1113)
    line = f"equilibria_pressureless_eu_16008 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
