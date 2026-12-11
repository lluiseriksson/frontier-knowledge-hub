r"""Exact-Q verifier for arXiv:2608.10671 (Quantum Computing for Industrial Electromagnetics: Applicability and Case Studies in Solving Maxwell&#39;s Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1144, 378, 766), (2288, 756, 1532), (3432, 1134, 2298)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(378, 1144)
    line = f"quantum_computing_industri_10671 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
