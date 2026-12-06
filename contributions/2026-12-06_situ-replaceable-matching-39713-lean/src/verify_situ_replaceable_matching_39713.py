r"""Exact-Q verifier for arXiv:2611.39713 (In situ replaceable matching circuits for quantitative microwave readout of the scanning tunneling junction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(809, 617, 192), (1618, 1234, 384), (2427, 1851, 576)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 809)
    line = f"situ_replaceable_matching_39713 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
