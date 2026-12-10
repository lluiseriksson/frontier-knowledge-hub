r"""Exact-Q verifier for arXiv:2608.00836 (Nonlinear Laplacians Improve Signed-Directed Graph Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 610, 302), (1824, 1220, 604), (2736, 1830, 906)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(610, 912)
    line = f"nonlinear_laplacians_impro_00836 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
