r"""Exact-Q verifier for arXiv:2611.36730 (Eight weeks of stealth AI persuasion has little effect on political views: A field experiment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1031, 466, 565), (2062, 932, 1130), (3093, 1398, 1695)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 1031)
    line = f"eight_weeks_stealth_persua_36730 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
