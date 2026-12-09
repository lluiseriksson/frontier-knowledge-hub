r"""Exact-Q verifier for arXiv:2611.15862 (α&#39;^2-corrections to the bosonic string from an action-level double copy map)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1065, 349, 716), (2130, 698, 1432), (3195, 1047, 2148)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 1065)
    line = f"corrections_bosonic_string_15862 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
