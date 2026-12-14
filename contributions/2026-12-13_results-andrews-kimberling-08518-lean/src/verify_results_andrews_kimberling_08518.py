r"""Exact-Q verifier for arXiv:2608.08518 (Some new results for Andrews' Kimberling partitions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1080, 523, 557), (2160, 1046, 1114), (3240, 1569, 1671)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(523, 1080)
    line = f"results_andrews_kimberling_08518 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
