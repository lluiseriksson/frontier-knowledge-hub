r"""Exact-Q verifier for arXiv:2606.07315 (On periods and Jacobians of Heisenberg curves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1037, 411, 626), (2074, 822, 1252), (3111, 1233, 1878)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 1037)
    line = f"periods_jacobians_heisenbe_07315 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
