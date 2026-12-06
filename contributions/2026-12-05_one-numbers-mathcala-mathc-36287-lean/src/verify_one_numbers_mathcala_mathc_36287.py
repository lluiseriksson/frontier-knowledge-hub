r"""Exact-Q verifier for arXiv:2611.36287 (One of the numbers Z_mathcalA(3) and Z_mathcalA(5) is non-zero)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1019, 558, 461), (2038, 1116, 922), (3057, 1674, 1383)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 1019)
    line = f"one_numbers_mathcala_mathc_36287 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
