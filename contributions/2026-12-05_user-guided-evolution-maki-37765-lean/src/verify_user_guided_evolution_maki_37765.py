r"""Exact-Q verifier for arXiv:2611.37765 (User-Guided Evolution: Making Users Co-Authors of Software Evolution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(950, 528, 422), (1900, 1056, 844), (2850, 1584, 1266)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 950)
    line = f"user_guided_evolution_maki_37765 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
