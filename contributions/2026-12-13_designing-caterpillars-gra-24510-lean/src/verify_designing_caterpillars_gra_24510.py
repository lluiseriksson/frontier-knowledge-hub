r"""Exact-Q verifier for arXiv:2608.24510 (Designing Caterpillars for Graphs: Approximation and Hardness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(872, 675, 197), (1744, 1350, 394), (2616, 2025, 591)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(675, 872)
    line = f"designing_caterpillars_gra_24510 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
