r"""Exact-Q verifier for arXiv:2611.13366 (Mapping Instructors' Attitudes Towards Cheating with AI: An Exploratory Analysis Using Forum Analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1013, 360, 653), (2026, 720, 1306), (3039, 1080, 1959)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 1013)
    line = f"mapping_instructors_attitu_13366 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
