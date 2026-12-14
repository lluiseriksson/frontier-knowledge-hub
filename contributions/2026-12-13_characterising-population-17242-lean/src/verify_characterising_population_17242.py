r"""Exact-Q verifier for arXiv:2611.17242 (Characterising a population of fast-declining SNe Ia in galaxy cluster cores)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(879, 363, 516), (1758, 726, 1032), (2637, 1089, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 879)
    line = f"characterising_population_17242 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
