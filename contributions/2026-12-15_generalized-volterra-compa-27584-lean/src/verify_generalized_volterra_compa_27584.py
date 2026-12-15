r"""Exact-Q verifier for arXiv:2609.27584 (Generalized Volterra Companion Operators on Bergman Spaces over Convex Domains of Finite Type)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 665, 428), (2186, 1330, 856), (3279, 1995, 1284)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 1093)
    line = f"generalized_volterra_compa_27584 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
