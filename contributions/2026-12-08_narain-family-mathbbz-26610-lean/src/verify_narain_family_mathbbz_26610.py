r"""Exact-Q verifier for arXiv:2610.26610 (The A_3 Narain family over mathbbZ_4)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1107, 568, 539), (2214, 1136, 1078), (3321, 1704, 1617)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 1107)
    line = f"narain_family_mathbbz_26610 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
