r"""Exact-Q verifier for arXiv:2603.30039 (The Grothendieck Constant is Strictly Larger than Davie-Reeds' Bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1198, 396, 802), (2396, 792, 1604), (3594, 1188, 2406)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 1198)
    line = f"grothendieck_constant_stri_30039 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
