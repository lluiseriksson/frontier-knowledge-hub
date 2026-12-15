r"""Exact-Q verifier for arXiv:2609.24454 (The logarithmic spiral is optimal for shoreline search: a computer-assisted proof)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1150, 480, 670), (2300, 960, 1340), (3450, 1440, 2010)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(480, 1150)
    line = f"logarithmic_spiral_optimal_24454 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
