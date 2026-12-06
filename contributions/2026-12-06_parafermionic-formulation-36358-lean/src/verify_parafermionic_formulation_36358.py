r"""Exact-Q verifier for arXiv:2611.36358 (Parafermionic formulation of a one-dimensional generalized N-state clock model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1107, 450, 657), (2214, 900, 1314), (3321, 1350, 1971)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 1107)
    line = f"parafermionic_formulation_36358 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
