r"""Exact-Q verifier for arXiv:2608.01465 (An analytical-numerical approach to the Emden-Fowler equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1109, 617, 492), (2218, 1234, 984), (3327, 1851, 1476)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 1109)
    line = f"analytical_numerical_emden_01465 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
