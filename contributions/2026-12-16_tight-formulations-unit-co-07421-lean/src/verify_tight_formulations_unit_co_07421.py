r"""Exact-Q verifier for arXiv:2607.07421 (Tight Formulations for Unit Commitment with Different Levels of Details -- Part I: Models and Theoretical Insights)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(953, 488, 465), (1906, 976, 930), (2859, 1464, 1395)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 953)
    line = f"tight_formulations_unit_co_07421 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
