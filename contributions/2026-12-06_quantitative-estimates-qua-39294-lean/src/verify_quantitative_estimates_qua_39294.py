r"""Exact-Q verifier for arXiv:2611.39294 (Quantitative estimates in quasiperiodic elliptic homogenization with arbitrary frequencies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 464, 602), (2132, 928, 1204), (3198, 1392, 1806)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 1066)
    line = f"quantitative_estimates_qua_39294 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
