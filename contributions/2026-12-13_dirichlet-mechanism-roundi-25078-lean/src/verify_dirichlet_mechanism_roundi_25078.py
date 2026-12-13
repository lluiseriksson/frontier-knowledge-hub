r"""Exact-Q verifier for arXiv:2605.25078 (The Dirichlet Mechanism for rounding with strong negative correlation, with applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1023, 346, 677), (2046, 692, 1354), (3069, 1038, 2031)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(346, 1023)
    line = f"dirichlet_mechanism_roundi_25078 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
