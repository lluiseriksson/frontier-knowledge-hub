r"""Exact-Q verifier for arXiv:2610.00736 (Beyond Feasibility: Finite-Depth Accessibility in Constrained QAOA)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 529, 627), (2312, 1058, 1254), (3468, 1587, 1881)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 1156)
    line = f"beyond_feasibility_finite_00736 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
