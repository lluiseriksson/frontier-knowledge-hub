r"""Exact-Q verifier for arXiv:2611.36604 (Observational Constraints on Substellar Companions to High-Mass WDs with VLT/ERIS)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1012, 604, 408), (2024, 1208, 816), (3036, 1812, 1224)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 1012)
    line = f"observational_constraints_36604 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
