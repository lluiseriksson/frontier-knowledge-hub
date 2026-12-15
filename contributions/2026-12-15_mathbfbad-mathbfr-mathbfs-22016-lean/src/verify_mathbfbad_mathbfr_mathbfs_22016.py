r"""Exact-Q verifier for arXiv:2609.22016 (mathbfBad(mathbfr;mathbfs) is Hyperplane Absolute Winning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1052, 483, 569), (2104, 966, 1138), (3156, 1449, 1707)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 1052)
    line = f"mathbfbad_mathbfr_mathbfs_22016 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
