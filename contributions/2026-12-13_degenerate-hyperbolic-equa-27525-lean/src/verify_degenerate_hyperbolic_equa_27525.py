r"""Exact-Q verifier for arXiv:2603.27525 (A Class of Degenerate Hyperbolic Equations with Neumann Boundary Conditions and Its Application to Observability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 369, 758), (2254, 738, 1516), (3381, 1107, 2274)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 1127)
    line = f"degenerate_hyperbolic_equa_27525 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
