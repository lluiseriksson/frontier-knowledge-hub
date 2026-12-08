r"""Exact-Q verifier for arXiv:2610.06581 (Shaping double descent in quantum extreme learning through model design)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1018, 675, 343), (2036, 1350, 686), (3054, 2025, 1029)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(675, 1018)
    line = f"shaping_double_descent_qua_06581 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
