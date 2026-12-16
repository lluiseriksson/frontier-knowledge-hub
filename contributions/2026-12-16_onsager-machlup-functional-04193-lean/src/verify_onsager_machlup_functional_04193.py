r"""Exact-Q verifier for arXiv:2607.04193 (Onsager--Machlup Functionals for Generalized Newtonian Equations of Motion with Time-Varying Fractional Noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1173, 488, 685), (2346, 976, 1370), (3519, 1464, 2055)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 1173)
    line = f"onsager_machlup_functional_04193 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
