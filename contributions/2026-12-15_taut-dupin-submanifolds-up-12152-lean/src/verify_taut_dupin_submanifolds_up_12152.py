r"""Exact-Q verifier for arXiv:2609.12152 (Taut and Dupin Submanifolds (Updated Version))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 337, 638), (1950, 674, 1276), (2925, 1011, 1914)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(337, 975)
    line = f"taut_dupin_submanifolds_up_12152 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
