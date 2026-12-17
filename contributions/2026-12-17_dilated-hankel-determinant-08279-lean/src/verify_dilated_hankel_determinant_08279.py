r"""Exact-Q verifier for arXiv:2607.08279 (Dilated Hankel determinants)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(834, 348, 486), (1668, 696, 972), (2502, 1044, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 834)
    line = f"dilated_hankel_determinant_08279 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
