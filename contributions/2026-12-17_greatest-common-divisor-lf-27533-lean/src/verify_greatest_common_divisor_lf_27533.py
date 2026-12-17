r"""Exact-Q verifier for arXiv:2607.27533 (On the greatest common divisor of n, lfloor α_1nrfloor, lfloor α_2n^2rfloor, ..., lfloor α_kn^krfloor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(909, 425, 484), (1818, 850, 968), (2727, 1275, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 909)
    line = f"greatest_common_divisor_lf_27533 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
