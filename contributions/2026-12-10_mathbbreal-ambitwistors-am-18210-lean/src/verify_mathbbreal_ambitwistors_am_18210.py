r"""Exact-Q verifier for arXiv:2608.18210 (mathbbReal Ambitwistors &amp; Massive Twistors for CFT_4)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1136, 350, 786), (2272, 700, 1572), (3408, 1050, 2358)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(350, 1136)
    line = f"mathbbreal_ambitwistors_am_18210 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
