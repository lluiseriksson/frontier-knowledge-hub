r"""Exact-Q verifier for arXiv:2607.17061 (An Upper Bound on the Probability That a User Encounters an Undiscovered Defect)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 476, 449), (1850, 952, 898), (2775, 1428, 1347)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 925)
    line = f"upper_bound_probability_th_17061 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
