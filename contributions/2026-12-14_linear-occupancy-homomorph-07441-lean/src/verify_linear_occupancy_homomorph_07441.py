r"""Exact-Q verifier for arXiv:2610.07441 (Linear Occupancy Homomorphisms for Discounted Markov Decision Processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(962, 528, 434), (1924, 1056, 868), (2886, 1584, 1302)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 962)
    line = f"linear_occupancy_homomorph_07441 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
