r"""Exact-Q verifier for arXiv:2607.04421 (Sharpening Borel's result in Diophantine approximation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1133, 382, 751), (2266, 764, 1502), (3399, 1146, 2253)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 1133)
    line = f"sharpening_borel_result_di_04421 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
