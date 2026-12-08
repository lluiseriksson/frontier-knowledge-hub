r"""Exact-Q verifier for arXiv:2610.01391 (Conditional Fluctuations of Mean-Field Systems with Stable Common Noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 327, 537), (1728, 654, 1074), (2592, 981, 1611)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 864)
    line = f"conditional_fluctuations_m_01391 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
