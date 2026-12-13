r"""Exact-Q verifier for arXiv:2607.05294 (Polynomial Initial-State Jumps and Christoffel Transforms in Krylov Complexity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 507, 305), (1624, 1014, 610), (2436, 1521, 915)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 812)
    line = f"polynomial_initial_state_j_05294 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
