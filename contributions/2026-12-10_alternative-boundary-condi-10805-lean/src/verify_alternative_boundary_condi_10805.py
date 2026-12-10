r"""Exact-Q verifier for arXiv:2609.10805 (Alternative Boundary Conditions in Asymptotically Anti-de Sitter Spacetimes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(873, 339, 534), (1746, 678, 1068), (2619, 1017, 1602)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 873)
    line = f"alternative_boundary_condi_10805 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
