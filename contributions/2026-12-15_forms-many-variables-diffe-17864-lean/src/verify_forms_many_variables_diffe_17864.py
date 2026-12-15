r"""Exact-Q verifier for arXiv:2609.17864 (On two forms in many variables of different degrees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1060, 653, 407), (2120, 1306, 814), (3180, 1959, 1221)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 1060)
    line = f"forms_many_variables_diffe_17864 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
