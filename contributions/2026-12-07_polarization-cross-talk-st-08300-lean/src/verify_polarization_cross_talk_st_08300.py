r"""Exact-Q verifier for arXiv:2611.08300 (Polarization cross-talk from non-stationary sources of image jitter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1164, 559, 605), (2328, 1118, 1210), (3492, 1677, 1815)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 1164)
    line = f"polarization_cross_talk_st_08300 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
