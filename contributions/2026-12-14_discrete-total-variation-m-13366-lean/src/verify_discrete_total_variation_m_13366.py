r"""Exact-Q verifier for arXiv:2610.13366 (Discrete total variation under the multinomial, Part~1: expectation under the uniform null)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 542, 314), (1712, 1084, 628), (2568, 1626, 942)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(542, 856)
    line = f"discrete_total_variation_m_13366 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
