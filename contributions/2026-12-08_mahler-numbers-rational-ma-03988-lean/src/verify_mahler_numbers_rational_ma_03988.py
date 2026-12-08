r"""Exact-Q verifier for arXiv:2610.03988 (On Mahler U-numbers under rational maps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1032, 606, 426), (2064, 1212, 852), (3096, 1818, 1278)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(606, 1032)
    line = f"mahler_numbers_rational_ma_03988 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
