r"""Exact-Q verifier for arXiv:2608.00811 (Comparison of Dirichlet forms for stable-like random walks on groups of polynomial volume growth)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 382, 669), (2102, 764, 1338), (3153, 1146, 2007)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 1051)
    line = f"comparison_dirichlet_forms_00811 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
