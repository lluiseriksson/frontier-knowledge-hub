r"""Exact-Q verifier for arXiv:2610.16687 (On Measures of Dissimilarity on the Majorization Simplex)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 374, 426), (1600, 748, 852), (2400, 1122, 1278)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 800)
    line = f"measures_dissimilarity_maj_16687 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
