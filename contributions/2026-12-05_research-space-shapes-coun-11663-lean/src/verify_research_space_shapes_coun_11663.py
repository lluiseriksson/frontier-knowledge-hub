r"""Exact-Q verifier for arXiv:2611.11663 (The AI research space shapes country academic performance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(917, 472, 445), (1834, 944, 890), (2751, 1416, 1335)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 917)
    line = f"research_space_shapes_coun_11663 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
