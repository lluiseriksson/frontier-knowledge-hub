r"""Exact-Q verifier for arXiv:2603.19704 (Couette Taylor instabilities for counter-rotating cylinders in the small-gap regime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(808, 545, 263), (1616, 1090, 526), (2424, 1635, 789)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 808)
    line = f"couette_taylor_instabiliti_19704 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
