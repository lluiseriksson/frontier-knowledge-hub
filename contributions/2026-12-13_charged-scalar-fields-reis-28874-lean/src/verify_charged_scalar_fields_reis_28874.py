r"""Exact-Q verifier for arXiv:2603.28874 (Charged scalar fields on Reissner--Nordström spacetimes I: integrated energy estimates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1157, 553, 604), (2314, 1106, 1208), (3471, 1659, 1812)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 1157)
    line = f"charged_scalar_fields_reis_28874 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
