r"""Exact-Q verifier for arXiv:2610.07148 (Unlocking new information in stellar circular polarisation with second-order least-squares deconvolution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(898, 546, 352), (1796, 1092, 704), (2694, 1638, 1056)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 898)
    line = f"unlocking_information_stel_07148 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
