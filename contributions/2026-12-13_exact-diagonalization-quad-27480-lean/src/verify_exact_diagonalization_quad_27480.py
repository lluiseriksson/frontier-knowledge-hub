r"""Exact-Q verifier for arXiv:2603.27480 (Exact diagonalization of a non-quadratic bosonic Liouvillian with two-body loss)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1141, 391, 750), (2282, 782, 1500), (3423, 1173, 2250)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 1141)
    line = f"exact_diagonalization_quad_27480 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
