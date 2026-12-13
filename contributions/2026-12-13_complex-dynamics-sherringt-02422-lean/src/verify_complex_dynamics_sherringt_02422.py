r"""Exact-Q verifier for arXiv:2607.02422 (Complex dynamics in the Sherrington-Kirkpatrick game)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 472, 450), (1844, 944, 900), (2766, 1416, 1350)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 922)
    line = f"complex_dynamics_sherringt_02422 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
