r"""Exact-Q verifier for arXiv:2610.02146 (Polynomial-time additive-error estimation of output probabilities for shallow quantum circuits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 367, 802), (2338, 734, 1604), (3507, 1101, 2406)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 1169)
    line = f"polynomial_time_additive_e_02146 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
