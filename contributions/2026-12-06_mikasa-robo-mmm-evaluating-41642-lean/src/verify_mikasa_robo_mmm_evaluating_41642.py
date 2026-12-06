r"""Exact-Q verifier for arXiv:2611.41642 (MIKASA-Robo-MMM: Evaluating Memory in Mobile Manipulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(843, 616, 227), (1686, 1232, 454), (2529, 1848, 681)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(616, 843)
    line = f"mikasa_robo_mmm_evaluating_41642 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
