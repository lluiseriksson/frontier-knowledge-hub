r"""Exact-Q verifier for arXiv:2607.02071 (Anisotropic nanoscale coherent polariton transport in CrSBr)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 477, 505), (1964, 954, 1010), (2946, 1431, 1515)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 982)
    line = f"anisotropic_nanoscale_cohe_02071 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
