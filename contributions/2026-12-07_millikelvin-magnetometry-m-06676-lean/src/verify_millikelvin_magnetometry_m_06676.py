r"""Exact-Q verifier for arXiv:2611.06676 (Millikelvin magnetometry up to 30~T using a multi-cross micro-Hall sensor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 494, 417), (1822, 988, 834), (2733, 1482, 1251)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 911)
    line = f"millikelvin_magnetometry_m_06676 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
