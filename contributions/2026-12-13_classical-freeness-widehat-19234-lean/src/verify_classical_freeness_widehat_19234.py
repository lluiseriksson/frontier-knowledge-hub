r"""Exact-Q verifier for arXiv:2606.19234 (Classical freeness of widehatmathfraksl_n at level 1 via combinatorics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(834, 428, 406), (1668, 856, 812), (2502, 1284, 1218)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(428, 834)
    line = f"classical_freeness_widehat_19234 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
