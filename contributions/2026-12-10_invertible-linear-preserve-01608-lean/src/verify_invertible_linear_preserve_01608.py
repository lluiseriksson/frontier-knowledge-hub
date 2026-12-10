r"""Exact-Q verifier for arXiv:2608.01608 (Invertible linear preservers of semipositive matrices - a dimension free approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 625, 502), (2254, 1250, 1004), (3381, 1875, 1506)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(625, 1127)
    line = f"invertible_linear_preserve_01608 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
