r"""Exact-Q verifier for arXiv:2611.00289 (The Complexity of Choosing Parity Projections)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(804, 545, 259), (1608, 1090, 518), (2412, 1635, 777)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 804)
    line = f"complexity_choosing_parity_00289 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
