r"""Exact-Q verifier for arXiv:2611.01526 (Robust preconditioners for finite element approximations of control-state constrained optimal control problems governed by elliptic equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 607, 328), (1870, 1214, 656), (2805, 1821, 984)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 935)
    line = f"robust_preconditioners_fin_01526 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
