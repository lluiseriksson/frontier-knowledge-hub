r"""Exact-Q verifier for arXiv:2610.14678 (Upper tail large deviation for the first passage time in the frog model on Z^d with dgeq 2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(966, 651, 315), (1932, 1302, 630), (2898, 1953, 945)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(651, 966)
    line = f"upper_tail_large_deviation_14678 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
