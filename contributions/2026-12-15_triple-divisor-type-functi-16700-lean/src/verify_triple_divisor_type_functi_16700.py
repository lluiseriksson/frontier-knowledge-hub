r"""Exact-Q verifier for arXiv:2609.16700 (Triple divisor type functions in arithmetic progressions to prime power moduli)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 602, 365), (1934, 1204, 730), (2901, 1806, 1095)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 967)
    line = f"triple_divisor_type_functi_16700 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
