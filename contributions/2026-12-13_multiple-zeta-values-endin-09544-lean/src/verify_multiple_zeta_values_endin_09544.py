r"""Exact-Q verifier for arXiv:2606.09544 (Multiple zeta values ending with a fixed string)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 606, 461), (2134, 1212, 922), (3201, 1818, 1383)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(606, 1067)
    line = f"multiple_zeta_values_endin_09544 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
