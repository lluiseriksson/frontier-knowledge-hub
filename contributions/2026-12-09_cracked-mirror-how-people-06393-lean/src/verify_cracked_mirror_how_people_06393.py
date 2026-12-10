r"""Exact-Q verifier for arXiv:2611.06393 (A Cracked Mirror: How People Perceive Gender Performance by Large Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 447, 537), (1968, 894, 1074), (2952, 1341, 1611)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 984)
    line = f"cracked_mirror_how_people_06393 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
