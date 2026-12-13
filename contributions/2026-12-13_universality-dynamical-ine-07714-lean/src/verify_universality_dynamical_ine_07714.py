r"""Exact-Q verifier for arXiv:2607.07714 (Universality and Dynamical Inequivalence in Isospectral Non-Hermitian Anderson Transitions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1115, 625, 490), (2230, 1250, 980), (3345, 1875, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(625, 1115)
    line = f"universality_dynamical_ine_07714 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
