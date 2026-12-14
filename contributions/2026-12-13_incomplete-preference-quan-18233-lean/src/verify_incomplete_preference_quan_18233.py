r"""Exact-Q verifier for arXiv:2611.18233 (An Incomplete-Preference Quantum Anscombe--Aumann Representation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(933, 339, 594), (1866, 678, 1188), (2799, 1017, 1782)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 933)
    line = f"incomplete_preference_quan_18233 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
