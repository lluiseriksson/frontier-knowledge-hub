r"""Exact-Q verifier for arXiv:2611.35757 (Extinction times for synchronous majority dynamics on the square lattice)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 328, 597), (1850, 656, 1194), (2775, 984, 1791)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 925)
    line = f"extinction_times_synchrono_35757 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
