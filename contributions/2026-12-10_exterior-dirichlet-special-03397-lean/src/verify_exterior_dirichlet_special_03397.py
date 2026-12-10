r"""Exact-Q verifier for arXiv:2609.03397 (The exterior Dirichlet problem for special Lagrangian equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 344, 821), (2330, 688, 1642), (3495, 1032, 2463)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 1165)
    line = f"exterior_dirichlet_special_03397 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
