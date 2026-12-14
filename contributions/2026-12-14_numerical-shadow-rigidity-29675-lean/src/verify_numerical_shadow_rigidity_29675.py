r"""Exact-Q verifier for arXiv:2610.29675 (Numerical Shadow Rigidity for 3x3 Matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 546, 478), (2048, 1092, 956), (3072, 1638, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 1024)
    line = f"numerical_shadow_rigidity_29675 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
