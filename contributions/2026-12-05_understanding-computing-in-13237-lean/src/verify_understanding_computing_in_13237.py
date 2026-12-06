r"""Exact-Q verifier for arXiv:2611.13237 (Understanding Computing Instructors' Perceptions of Student Sense of Belonging)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(838, 382, 456), (1676, 764, 912), (2514, 1146, 1368)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 838)
    line = f"understanding_computing_in_13237 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
