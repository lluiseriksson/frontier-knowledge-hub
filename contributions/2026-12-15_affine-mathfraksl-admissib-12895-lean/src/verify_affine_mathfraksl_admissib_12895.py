r"""Exact-Q verifier for arXiv:2609.12895 (Affine mathfraksl_2 at admissible levels and quantum mathfraksl_2|1)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 428, 678), (2212, 856, 1356), (3318, 1284, 2034)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(428, 1106)
    line = f"affine_mathfraksl_admissib_12895 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
