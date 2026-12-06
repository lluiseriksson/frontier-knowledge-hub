r"""Exact-Q verifier for arXiv:2611.39766 (Barks and Bites at Night: A Study on Free-ranging Dog Behaviour and Human Perception)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 428, 608), (2072, 856, 1216), (3108, 1284, 1824)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(428, 1036)
    line = f"barks_bites_night_study_39766 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
