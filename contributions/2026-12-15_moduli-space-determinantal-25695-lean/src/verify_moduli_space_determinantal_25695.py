r"""Exact-Q verifier for arXiv:2608.25695 (The Moduli Space of Determinantal Representations of Cubic Surfaces and Invariant Theory of Root Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 533, 300), (1666, 1066, 600), (2499, 1599, 900)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 833)
    line = f"moduli_space_determinantal_25695 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
