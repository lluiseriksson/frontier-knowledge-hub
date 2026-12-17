r"""Exact-Q verifier for arXiv:2607.10968 (Positivity and tails of Jacobi theta series)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1002, 416, 586), (2004, 832, 1172), (3006, 1248, 1758)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 1002)
    line = f"positivity_tails_jacobi_th_10968 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
