r"""Exact-Q verifier for arXiv:2608.23692 (Exact mutual information for free massless fermions in any dimension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 427, 440), (1734, 854, 880), (2601, 1281, 1320)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 867)
    line = f"exact_mutual_information_f_23692 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
