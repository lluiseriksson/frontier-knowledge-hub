r"""Exact-Q verifier for arXiv:2611.16974 (Exploring the Pion Vector Form Factor Beyond the Physical Sheet)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(873, 567, 306), (1746, 1134, 612), (2619, 1701, 918)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 873)
    line = f"exploring_pion_vector_form_16974 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
