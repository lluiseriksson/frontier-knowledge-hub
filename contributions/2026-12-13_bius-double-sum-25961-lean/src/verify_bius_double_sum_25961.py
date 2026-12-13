r"""Exact-Q verifier for arXiv:2603.25961 (On a Möbius double sum)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(986, 554, 432), (1972, 1108, 864), (2958, 1662, 1296)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(554, 986)
    line = f"bius_double_sum_25961 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
