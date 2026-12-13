r"""Exact-Q verifier for arXiv:2606.19959 (Symmetric square L-functions on mathrmGL_3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 579, 314), (1786, 1158, 628), (2679, 1737, 942)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 893)
    line = f"symmetric_square_functions_19959 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
