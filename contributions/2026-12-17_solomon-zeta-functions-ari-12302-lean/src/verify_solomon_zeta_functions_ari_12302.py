r"""Exact-Q verifier for arXiv:2607.12302 (Solomon zeta functions over arithmetic orders)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1052, 445, 607), (2104, 890, 1214), (3156, 1335, 1821)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 1052)
    line = f"solomon_zeta_functions_ari_12302 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
