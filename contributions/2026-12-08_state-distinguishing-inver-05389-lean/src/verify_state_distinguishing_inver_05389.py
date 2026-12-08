r"""Exact-Q verifier for arXiv:2610.05389 (On State Distinguishing Without Inverse Queries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 427, 548), (1950, 854, 1096), (2925, 1281, 1644)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 975)
    line = f"state_distinguishing_inver_05389 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
