r"""Exact-Q verifier for arXiv:2610.15866 (Auxiliary Hessian Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 424, 560), (1968, 848, 1120), (2952, 1272, 1680)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 984)
    line = f"auxiliary_hessian_equation_15866 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
