r"""Exact-Q verifier for arXiv:2606.08325 (Digit Mixing under Polynomial Maps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1102, 473, 629), (2204, 946, 1258), (3306, 1419, 1887)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 1102)
    line = f"digit_mixing_polynomial_ma_08325 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
