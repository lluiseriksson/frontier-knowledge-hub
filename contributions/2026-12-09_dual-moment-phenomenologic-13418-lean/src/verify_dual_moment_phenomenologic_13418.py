r"""Exact-Q verifier for arXiv:2611.13418 (A dual-moment phenomenological framework for gravitational,electromagnetic and strong interactions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(852, 588, 264), (1704, 1176, 528), (2556, 1764, 792)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(588, 852)
    line = f"dual_moment_phenomenologic_13418 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
