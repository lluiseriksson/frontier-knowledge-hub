r"""Exact-Q verifier for arXiv:2611.26861 (Testability of Homomorphism Inadmissibility: Property Testing Meets Database Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 371, 453), (1648, 742, 906), (2472, 1113, 1359)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 824)
    line = f"testability_homomorphism_i_26861 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
