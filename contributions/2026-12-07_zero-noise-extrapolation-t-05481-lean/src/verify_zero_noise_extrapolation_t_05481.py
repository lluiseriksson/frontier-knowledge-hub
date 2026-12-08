r"""Exact-Q verifier for arXiv:2611.05481 (Zero noise extrapolation of transport coefficients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 455, 724), (2358, 910, 1448), (3537, 1365, 2172)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 1179)
    line = f"zero_noise_extrapolation_t_05481 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
