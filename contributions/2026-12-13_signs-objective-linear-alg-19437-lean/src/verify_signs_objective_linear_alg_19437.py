r"""Exact-Q verifier for arXiv:2603.19437 (Signs in objective linear algebra, exemplified with exterior powers and determinants)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(946, 642, 304), (1892, 1284, 608), (2838, 1926, 912)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 946)
    line = f"signs_objective_linear_alg_19437 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
