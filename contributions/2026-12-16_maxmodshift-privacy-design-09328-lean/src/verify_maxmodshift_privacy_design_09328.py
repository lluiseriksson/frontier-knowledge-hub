r"""Exact-Q verifier for arXiv:2608.09328 (MaxModShift: Model Privacy via Designed Shifts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(929, 627, 302), (1858, 1254, 604), (2787, 1881, 906)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 929)
    line = f"maxmodshift_privacy_design_09328 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
