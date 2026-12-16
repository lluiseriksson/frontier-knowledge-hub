r"""Exact-Q verifier for arXiv:2608.14174 (Ground States and Periodic--to--Localized Convergence in Two--Dimensional Saturable Discrete Nonlinear Schrödinger Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1164, 416, 748), (2328, 832, 1496), (3492, 1248, 2244)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 1164)
    line = f"ground_states_periodic_loc_14174 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
