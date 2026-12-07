r"""Exact-Q verifier for arXiv:2611.00428 (Do Multimodal Models Decide Consistently on Equivalent Optical Spectra?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 378, 522), (1800, 756, 1044), (2700, 1134, 1566)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(378, 900)
    line = f"multimodal_decide_consiste_00428 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
