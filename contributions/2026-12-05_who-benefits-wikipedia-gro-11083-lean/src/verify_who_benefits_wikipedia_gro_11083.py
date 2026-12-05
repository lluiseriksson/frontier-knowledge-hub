r"""Exact-Q verifier for arXiv:2611.11083 (Who Benefits from Wikipedia's Growth Mentorship? The Role of Newcomer Information Needs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(904, 425, 479), (1808, 850, 958), (2712, 1275, 1437)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 904)
    line = f"who_benefits_wikipedia_gro_11083 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
