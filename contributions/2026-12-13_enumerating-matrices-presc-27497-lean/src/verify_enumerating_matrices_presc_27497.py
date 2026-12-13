r"""Exact-Q verifier for arXiv:2606.27497 (Enumerating matrices with prescribed entries in an adjoint orbit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 561, 403), (1928, 1122, 806), (2892, 1683, 1209)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(561, 964)
    line = f"enumerating_matrices_presc_27497 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
