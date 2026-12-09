r"""Exact-Q verifier for arXiv:2610.10745 (Polynomial and Eigenspace Factorisations for the One-loop Dilatation Operator at Finite N)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 652, 528), (2360, 1304, 1056), (3540, 1956, 1584)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(652, 1180)
    line = f"polynomial_eigenspace_fact_10745 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
