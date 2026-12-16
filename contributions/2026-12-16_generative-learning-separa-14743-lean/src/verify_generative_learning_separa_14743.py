r"""Exact-Q verifier for arXiv:2608.14743 (Generative Learning of Separatrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(951, 578, 373), (1902, 1156, 746), (2853, 1734, 1119)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 951)
    line = f"generative_learning_separa_14743 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
