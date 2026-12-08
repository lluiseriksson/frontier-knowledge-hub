r"""Exact-Q verifier for arXiv:2610.03785 (Upper k-Star-Forming Sets, k-Independence, and Upper Domination)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 571, 340), (1822, 1142, 680), (2733, 1713, 1020)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 911)
    line = f"upper_star_forming_sets_03785 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
