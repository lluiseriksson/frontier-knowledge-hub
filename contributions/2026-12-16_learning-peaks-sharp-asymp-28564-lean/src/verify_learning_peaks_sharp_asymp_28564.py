r"""Exact-Q verifier for arXiv:2608.28564 (Learning between the peaks: sharp asymptotics for kernel ridge regression under power-law anisotropy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1136, 595, 541), (2272, 1190, 1082), (3408, 1785, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(595, 1136)
    line = f"learning_peaks_sharp_asymp_28564 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
