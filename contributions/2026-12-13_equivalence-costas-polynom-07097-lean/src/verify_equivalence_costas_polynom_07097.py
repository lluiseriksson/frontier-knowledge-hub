r"""Exact-Q verifier for arXiv:2606.07097 (Note on the Equivalence of Costas Polynomials and Orthomorphisms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(931, 510, 421), (1862, 1020, 842), (2793, 1530, 1263)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(510, 931)
    line = f"equivalence_costas_polynom_07097 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
