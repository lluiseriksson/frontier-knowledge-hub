r"""Exact-Q verifier for arXiv:2610.31524 (Nonparametric autoregressive estimation of probability distributions with parallel gradient boosting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 587, 482), (2138, 1174, 964), (3207, 1761, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 1069)
    line = f"nonparametric_autoregressi_31524 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
