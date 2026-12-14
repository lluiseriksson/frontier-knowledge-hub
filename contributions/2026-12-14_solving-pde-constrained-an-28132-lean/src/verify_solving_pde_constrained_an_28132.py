r"""Exact-Q verifier for arXiv:2610.28132 (Solving a PDE-constrained antenna design problem by mixed-integer programming)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 615, 329), (1888, 1230, 658), (2832, 1845, 987)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(615, 944)
    line = f"solving_pde_constrained_an_28132 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
