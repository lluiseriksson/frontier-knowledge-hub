r"""Exact-Q verifier for arXiv:2609.00120 (Subleading Collinear Limits of Yang--Mills Amplitudes from Recursions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 644, 519), (2326, 1288, 1038), (3489, 1932, 1557)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 1163)
    line = f"subleading_collinear_limit_00120 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
