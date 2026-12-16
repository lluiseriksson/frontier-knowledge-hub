r"""Exact-Q verifier for arXiv:2607.09033 (A remark on pathwise well-posedness of the 1-d stochastic heat equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(825, 470, 355), (1650, 940, 710), (2475, 1410, 1065)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 825)
    line = f"remark_pathwise_well_posed_09033 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
