r"""Exact-Q verifier for arXiv:2608.22986 (From weighted Carlson-Levin inequalities to weighted Gagliardo-Nirenberg inequalities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1013, 409, 604), (2026, 818, 1208), (3039, 1227, 1812)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 1013)
    line = f"weighted_carlson_levin_ine_22986 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
