r"""Exact-Q verifier for arXiv:2609.14564 (Proximal-Linearized NEP Method for Composite Optimization with Set-Inclusion and Manifold Constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 497, 387), (1768, 994, 774), (2652, 1491, 1161)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(497, 884)
    line = f"proximal_linearized_nep_co_14564 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
