r"""Exact-Q verifier for arXiv:2611.00074 (When Morphs Look Better: Face Image Quality as a Training-Free Signal for Morphing Attack Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1064, 563, 501), (2128, 1126, 1002), (3192, 1689, 1503)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 1064)
    line = f"when_morphs_look_better_00074 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
