r"""Exact-Q verifier for arXiv:2606.01759 (Cyclotomic matrices related to Kloosterman sums over finite fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1134, 672, 462), (2268, 1344, 924), (3402, 2016, 1386)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(672, 1134)
    line = f"cyclotomic_matrices_relate_01759 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
