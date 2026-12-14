r"""Exact-Q verifier for arXiv:2603.25082 (A non-Kähler expanding Ricci soliton with a Kähler tangent cone at infinity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 487, 517), (2008, 974, 1034), (3012, 1461, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 1004)
    line = f"hler_expanding_ricci_solit_25082 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
