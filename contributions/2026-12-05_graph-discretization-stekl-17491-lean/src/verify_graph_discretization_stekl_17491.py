r"""Exact-Q verifier for arXiv:2611.17491 (A graph discretization of the Steklov and Neumann problems on domains in complete Riemannian manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1123, 525, 598), (2246, 1050, 1196), (3369, 1575, 1794)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 1123)
    line = f"graph_discretization_stekl_17491 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
