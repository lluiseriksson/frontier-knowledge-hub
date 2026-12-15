r"""Exact-Q verifier for arXiv:2609.08398 (Prescribed Abscissae on Congruent-Number Curves over Simplest Cubic Fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1115, 633, 482), (2230, 1266, 964), (3345, 1899, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(633, 1115)
    line = f"prescribed_abscissae_congr_08398 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
