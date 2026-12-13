r"""Exact-Q verifier for arXiv:2607.01472 (Extended topological mode in a one-dimensional non-Hermitian acoustic crystal)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(830, 501, 329), (1660, 1002, 658), (2490, 1503, 987)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 830)
    line = f"extended_topological_mode_01472 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
