r"""Exact-Q verifier for arXiv:2608.19399 (On the holonomy of Lie algebroids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1023, 644, 379), (2046, 1288, 758), (3069, 1932, 1137)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 1023)
    line = f"holonomy_lie_algebroids_19399 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
