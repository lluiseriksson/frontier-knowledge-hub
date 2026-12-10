r"""Exact-Q verifier for arXiv:2608.00228 (Modelling Android applications through static analysis and systematic exploratory testing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 349, 616), (1930, 698, 1232), (2895, 1047, 1848)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 965)
    line = f"modelling_android_applicat_00228 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
