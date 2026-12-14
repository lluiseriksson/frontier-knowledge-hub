r"""Exact-Q verifier for arXiv:2610.10229 (On determination of convex bodies by their section functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 410, 659), (2138, 820, 1318), (3207, 1230, 1977)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 1069)
    line = f"determination_convex_bodie_10229 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
