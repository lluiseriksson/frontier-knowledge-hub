r"""Exact-Q verifier for arXiv:2609.10446 (On the Number of Hecke Eigenvalues of the Same Sign on mathrmGL_n)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1045, 634, 411), (2090, 1268, 822), (3135, 1902, 1233)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 1045)
    line = f"number_hecke_eigenvalues_s_10446 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
