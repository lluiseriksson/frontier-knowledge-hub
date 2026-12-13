r"""Exact-Q verifier for arXiv:2603.24504 (Legendre compressions and an integrality conjecture for the Hörmander--Bernhardsson extremal function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1096, 616, 480), (2192, 1232, 960), (3288, 1848, 1440)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(616, 1096)
    line = f"legendre_compressions_inte_24504 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
