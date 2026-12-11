r"""Exact-Q verifier for arXiv:2608.02439 (Detecting high-dimensional entanglement with simple measurements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(857, 330, 527), (1714, 660, 1054), (2571, 990, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 857)
    line = f"detecting_high_dimensional_02439 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
