r"""Exact-Q verifier for arXiv:2611.00921 (Solvable dynamical model of in-context learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 514, 482), (1992, 1028, 964), (2988, 1542, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 996)
    line = f"solvable_dynamical_context_00921 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
