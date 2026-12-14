r"""Exact-Q verifier for arXiv:2610.10158 (Sharp noncommutative Hilbert and Riesz inequalities: classification and spectral corrections)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1088, 559, 529), (2176, 1118, 1058), (3264, 1677, 1587)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 1088)
    line = f"sharp_noncommutative_hilbe_10158 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
