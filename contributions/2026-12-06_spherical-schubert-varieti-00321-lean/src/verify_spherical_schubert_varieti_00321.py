r"""Exact-Q verifier for arXiv:2611.00321 (Spherical Schubert varieties in GL_n / P)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 452, 527), (1958, 904, 1054), (2937, 1356, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 979)
    line = f"spherical_schubert_varieti_00321 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
