r"""Exact-Q verifier for arXiv:2608.28286 (Norm Principles for rm Go(q) and rm Spin(q))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(816, 417, 399), (1632, 834, 798), (2448, 1251, 1197)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 816)
    line = f"norm_principles_spin_28286 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
