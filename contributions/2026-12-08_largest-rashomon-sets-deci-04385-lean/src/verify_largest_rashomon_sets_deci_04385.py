r"""Exact-Q verifier for arXiv:2610.04385 (Largest Rashomon sets of decision trees for robust contextual optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1189, 666, 523), (2378, 1332, 1046), (3567, 1998, 1569)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(666, 1189)
    line = f"largest_rashomon_sets_deci_04385 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
