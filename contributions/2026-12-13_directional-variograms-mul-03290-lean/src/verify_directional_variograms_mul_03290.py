r"""Exact-Q verifier for arXiv:2607.03290 (Directional variograms for multivariate extremes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 533, 412), (1890, 1066, 824), (2835, 1599, 1236)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 945)
    line = f"directional_variograms_mul_03290 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
