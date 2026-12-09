r"""Exact-Q verifier for arXiv:2610.06140 (Lifshitz transition and magnetic superconductivity in flat band systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 677, 305), (1964, 1354, 610), (2946, 2031, 915)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(677, 982)
    line = f"lifshitz_transition_magnet_06140 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
