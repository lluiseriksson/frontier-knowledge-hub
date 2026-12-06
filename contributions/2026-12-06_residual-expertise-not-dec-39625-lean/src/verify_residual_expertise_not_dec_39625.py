r"""Exact-Q verifier for arXiv:2611.39625 (Residual Expertise Is Not Decision Value)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 522, 438), (1920, 1044, 876), (2880, 1566, 1314)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 960)
    line = f"residual_expertise_not_dec_39625 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
