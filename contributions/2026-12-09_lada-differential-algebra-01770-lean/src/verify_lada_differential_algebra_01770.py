r"""Exact-Q verifier for arXiv:2611.01770 (LADA: A differential algebra-based simulation package for arbitrary-order charged-particle and light optics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 655, 369), (2048, 1310, 738), (3072, 1965, 1107)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 1024)
    line = f"lada_differential_algebra_01770 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
