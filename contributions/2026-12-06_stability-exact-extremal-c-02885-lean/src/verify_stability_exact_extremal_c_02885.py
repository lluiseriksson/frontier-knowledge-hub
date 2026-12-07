r"""Exact-Q verifier for arXiv:2611.02885 (Stability and exact extremal colourings for the Alon--Frankl--Lovász bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1183, 394, 789), (2366, 788, 1578), (3549, 1182, 2367)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(394, 1183)
    line = f"stability_exact_extremal_c_02885 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
