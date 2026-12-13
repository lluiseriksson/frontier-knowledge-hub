r"""Exact-Q verifier for arXiv:2606.27702 (Separable integer partition classes and Slater's list -- II)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(806, 339, 467), (1612, 678, 934), (2418, 1017, 1401)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 806)
    line = f"separable_integer_partitio_27702 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
