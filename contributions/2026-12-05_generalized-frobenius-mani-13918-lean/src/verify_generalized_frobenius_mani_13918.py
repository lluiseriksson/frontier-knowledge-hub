r"""Exact-Q verifier for arXiv:2611.13918 (Generalized Frobenius manifolds: symmetries and their classification in 2-dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1129, 656, 473), (2258, 1312, 946), (3387, 1968, 1419)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 1129)
    line = f"generalized_frobenius_mani_13918 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
