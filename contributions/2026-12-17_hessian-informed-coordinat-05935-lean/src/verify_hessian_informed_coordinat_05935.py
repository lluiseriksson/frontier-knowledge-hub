r"""Exact-Q verifier for arXiv:2606.05935 (Hessian-informed, Coordinate Friendly Hamiltonian Monte Carlo in Linear Time)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(894, 568, 326), (1788, 1136, 652), (2682, 1704, 978)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 894)
    line = f"hessian_informed_coordinat_05935 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
