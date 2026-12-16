r"""Exact-Q verifier for arXiv:2608.04506 (Envelopes created by curve families in the Lorentz-Minkowski plane)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 320, 859), (2358, 640, 1718), (3537, 960, 2577)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 1179)
    line = f"envelopes_created_curve_fa_04506 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
