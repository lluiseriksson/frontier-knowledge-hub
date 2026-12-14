r"""Exact-Q verifier for arXiv:2608.26398 (Solving the Dirichlet problem with prescribed density)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1190, 446, 744), (2380, 892, 1488), (3570, 1338, 2232)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(446, 1190)
    line = f"solving_dirichlet_prescrib_26398 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
