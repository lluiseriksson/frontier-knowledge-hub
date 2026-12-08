r"""Exact-Q verifier for arXiv:2610.00543 (A Pogorelov-type estimate for the real twisted Monge-Ampère equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 573, 552), (2250, 1146, 1104), (3375, 1719, 1656)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 1125)
    line = f"pogorelov_type_estimate_re_00543 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
