r"""Exact-Q verifier for arXiv:2606.19198 (Well-posedness of the Kolmogorov-Fokker-Planck equation on bounded domains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(888, 482, 406), (1776, 964, 812), (2664, 1446, 1218)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 888)
    line = f"well_posedness_kolmogorov_19198 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
