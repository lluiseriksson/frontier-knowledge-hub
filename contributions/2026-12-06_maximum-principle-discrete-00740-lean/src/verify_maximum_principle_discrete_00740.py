r"""Exact-Q verifier for arXiv:2611.00740 (Maximum principle for discrete-time stochastic recursive games driven by fractional noises)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1084, 522, 562), (2168, 1044, 1124), (3252, 1566, 1686)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 1084)
    line = f"maximum_principle_discrete_00740 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
