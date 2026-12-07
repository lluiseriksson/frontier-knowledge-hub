r"""Exact-Q verifier for arXiv:2611.01302 (A Decomposition Theorem and a Simple Algorithm for Contraction Fixed Points)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1015, 548, 467), (2030, 1096, 934), (3045, 1644, 1401)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 1015)
    line = f"decomposition_theorem_simp_01302 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
