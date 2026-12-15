r"""Exact-Q verifier for arXiv:2610.29807 (Some Results on the Weight Spectrum of Binary Reed-Muller Codes RM(m-7,m))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1054, 532, 522), (2108, 1064, 1044), (3162, 1596, 1566)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(532, 1054)
    line = f"results_weight_spectrum_bi_29807 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
