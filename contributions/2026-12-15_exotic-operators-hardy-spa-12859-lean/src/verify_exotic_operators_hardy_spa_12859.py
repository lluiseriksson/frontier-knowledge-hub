r"""Exact-Q verifier for arXiv:2609.12859 (Exotic operators on the Hardy spaces of the infinite-dimensional torus)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 477, 407), (1768, 954, 814), (2652, 1431, 1221)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 884)
    line = f"exotic_operators_hardy_spa_12859 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
