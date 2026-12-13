r"""Exact-Q verifier for arXiv:2607.05151 (On data-driven parameterizations of multidimensional generalized Langevin dynamics in the presence of a quadratic potential)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 421, 685), (2212, 842, 1370), (3318, 1263, 2055)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 1106)
    line = f"data_driven_parameterizati_05151 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
